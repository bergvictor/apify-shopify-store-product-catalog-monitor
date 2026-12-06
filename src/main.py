"""Apify Actor entry point for Shopify Product, Price, Discount & Stock Monitor."""
from __future__ import annotations

import asyncio
import httpx
from apify import Actor

from .scraper import scrape_shopify_store

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "application/json,text/html;q=0.9,*/*;q=0.8",
}


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        store_urls = [str(u).strip() for u in (inp.get("storeUrls") or []) if str(u).strip()]
        max_products = max(1, min(5000, int(inp.get("maxProductsPerStore", 100))))
        in_stock_only = bool(inp.get("inStockOnly", False))
        on_sale_only = bool(inp.get("onSaleOnly", False))
        search_query = str(inp.get("searchQuery") or "").strip()
        concurrency = max(1, min(15, int(inp.get("concurrency", 5))))

        if not store_urls:
            Actor.log.warning("No storeUrls provided in input.")
            return

        sem = asyncio.Semaphore(concurrency)
        stats = {"stores": len(store_urls), "okStores": 0, "failedStores": 0, "productsPushed": 0}
        limits = httpx.Limits(max_connections=concurrency * 2, max_keepalive_connections=concurrency)

        async with httpx.AsyncClient(headers=HEADERS, timeout=18.0, limits=limits) as client:
            async def _run_store(url: str) -> None:
                async with sem:
                    rows, err = await scrape_shopify_store(
                        url,
                        client,
                        max_products=max_products,
                        in_stock_only=in_stock_only,
                        on_sale_only=on_sale_only,
                        search_query=search_query,
                    )
                    if err and not rows:
                        stats["failedStores"] += 1
                        Actor.log.warning(f"Failed store {url}: {err}")
                        return
                    stats["okStores"] += 1
                    if rows:
                        await Actor.push_data(rows)
                        stats["productsPushed"] += len(rows)
                        try:
                            await Actor.charge(event_name="product-extracted", count=len(rows))
                        except Exception:
                            pass

            await asyncio.gather(*(_run_store(u) for u in store_urls))

        await Actor.set_value("OUTPUT", stats)
