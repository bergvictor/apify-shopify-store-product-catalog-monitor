"""Fast zero-proxy Shopify product catalog, pricing, discount, and stock extractor."""
from __future__ import annotations

import asyncio
import ipaddress
import re
import socket
from urllib.parse import urlparse

import httpx

COLLECTION_RE = re.compile(r"/collections/([A-Za-z0-9_\-]+)", re.I)


def normalize_store_target(raw: str) -> tuple[str, str, str | None]:
    """Return (origin, host, collection_handle_or_None) for a store or collection URL."""
    s = raw.strip()
    if not s:
        return "", "", None
    if not re.match(r"^https?://", s, re.I):
        s = "https://" + s
    p = urlparse(s)
    if not p.netloc:
        return "", "", None
    host = p.netloc.lower().split(":", 1)[0]
    origin = f"{p.scheme.lower()}://{p.netloc.lower()}"
    m = COLLECTION_RE.search(p.path or "")
    handle = m.group(1) if m else None
    return origin, host, handle


def is_public_host(hostname: str) -> bool:
    if not hostname or hostname.lower() in {"localhost", "localhost.localdomain"}:
        return False
    try:
        infos = socket.getaddrinfo(hostname, None)
    except OSError:
        return False
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            return False
    return True


def _to_float(val: object) -> float | None:
    if val is None or val == "":
        return None
    try:
        return round(float(val), 2)
    except (TypeError, ValueError):
        return None


def parse_shopify_product(raw: dict, origin: str, store: str, currency: str | None = None) -> dict:
    variants = raw.get("variants") or []
    prices = [p for v in variants if (p := _to_float(v.get("price"))) is not None]
    compares = [c for v in variants if (c := _to_float(v.get("compare_at_price"))) is not None and c > 0]
    price = prices[0] if prices else None
    compare_at = compares[0] if compares else None
    min_price = min(prices) if prices else None
    max_price = max(prices) if prices else None

    discount_pct = 0.0
    if price is not None and compare_at is not None and compare_at > price:
        discount_pct = round(((compare_at - price) / compare_at) * 100.0, 1)

    avail_count = sum(1 for v in variants if v.get("available") is True)
    skus = sorted({str(v.get("sku")).strip() for v in variants if str(v.get("sku") or "").strip()})[:20]

    images = raw.get("images") or []
    img_url = images[0].get("src") if images and isinstance(images[0], dict) else None
    raw_tags = raw.get("tags") or []
    tags = [t.strip() for t in (raw_tags.split(",") if isinstance(raw_tags, str) else raw_tags) if str(t).strip()]
    handle = str(raw.get("handle") or "")

    return {
        "store": store,
        "productId": int(raw.get("id") or 0),
        "title": str(raw.get("title") or "").strip(),
        "handle": handle,
        "url": f"{origin}/products/{handle}" if handle else origin,
        "vendor": str(raw.get("vendor") or "").strip(),
        "productType": str(raw.get("product_type") or "").strip(),
        "tags": tags[:25],
        "currency": currency,
        "price": price,
        "compareAtPrice": compare_at,
        "minPrice": min_price,
        "maxPrice": max_price,
        "discountPct": discount_pct,
        "inStock": avail_count > 0,
        "availableVariants": avail_count,
        "totalVariants": len(variants),
        "skus": skus,
        "imageUrl": img_url,
        "imageCount": len(images),
        "publishedAt": raw.get("published_at"),
        "updatedAt": raw.get("updated_at"),
    }


def matches_filters(row: dict, *, in_stock_only: bool, on_sale_only: bool, query: str) -> bool:
    if in_stock_only and not row["inStock"]:
        return False
    if on_sale_only and row["discountPct"] <= 0:
        return False
    if query:
        q = query.lower()
        hay = " ".join([row["title"], row["vendor"], row["productType"], " ".join(row["tags"])]).lower()
        if q not in hay:
            return False
    return True


async def _get_with_retry(client: httpx.AsyncClient, url: str) -> httpx.Response:
    for attempt in range(3):
        r = await client.get(url, follow_redirects=True)
        if r.status_code != 429 or attempt == 2:
            return r
        wait_s = min(6.0, float(r.headers.get("Retry-After") or (1.2 * (attempt + 1))))
        await asyncio.sleep(wait_s)
    return r


async def _detect_currency(client: httpx.AsyncClient, origin: str) -> str | None:
    try:
        r = await client.get(origin + "/meta.json", follow_redirects=True)
        if r.status_code == 200 and "json" in r.headers.get("content-type", "").lower():
            cur = r.json().get("currency")
            if isinstance(cur, str) and len(cur.strip()) == 3:
                return cur.strip().upper()
    except Exception:
        pass
    return None


async def scrape_shopify_store(
    raw_url: str,
    client: httpx.AsyncClient,
    *,
    max_products: int = 100,
    in_stock_only: bool = False,
    on_sale_only: bool = False,
    search_query: str = "",
    check_dns: bool = True,
) -> tuple[list[dict], str | None]:
    """Return (products, error_or_None) for one Shopify store or collection."""
    origin, host, col_handle = normalize_store_target(raw_url)
    if not origin:
        return [], "invalid_url"
    if check_dns and not is_public_host(host):
        return [], "blocked_or_unresolvable_host"

    store = host.removeprefix("www.")
    base_ep = f"{origin}/collections/{col_handle}/products.json" if col_handle else f"{origin}/products.json"
    per_page = min(250, max(1, max_products)) if (not in_stock_only and not on_sale_only and not search_query) else 250

    collected: list[dict] = []
    seen_ids: set[int] = set()
    max_pages = max(1, min(40, (max_products // 250) + 3))
    currency: str | None = None

    for page in range(1, max_pages + 1):
        if len(collected) >= max_products:
            break
        if page > 1:
            await asyncio.sleep(0.35)
        try:
            r = await _get_with_retry(client, f"{base_ep}?limit={per_page}&page={page}")
            if r.status_code == 404 and col_handle and page == 1:
                return [], "collection_not_found"
            if r.status_code >= 400:
                return collected, (f"http_{r.status_code}" if not collected else None)
            payload = r.json()
        except Exception as exc:
            return collected, (type(exc).__name__ if not collected else None)

        batch = payload.get("products") if isinstance(payload, dict) else None
        if not batch:
            break

        if page == 1:
            currency = await _detect_currency(client, origin)

        for raw in batch:
            pid = int(raw.get("id") or 0)
            if pid and pid in seen_ids:
                continue
            seen_ids.add(pid)
            row = parse_shopify_product(raw, origin, store, currency=currency)
            if matches_filters(row, in_stock_only=in_stock_only, on_sale_only=on_sale_only, query=search_query):
                collected.append(row)
                if len(collected) >= max_products:
                    break

        if len(batch) < per_page:
            break

    return collected, None
