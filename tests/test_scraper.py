"""Offline unit tests for Shopify Store Product, Price, Discount & Stock Scraper."""
from __future__ import annotations

import asyncio
import json
import httpx

from src.scraper import normalize_store_target, scrape_shopify_store

SAMPLE_PRODUCTS = {
    "products": [
        {
            "id": 1001,
            "title": "Merino Wool Runner",
            "handle": "merino-wool-runner",
            "vendor": "Allbirds",
            "product_type": "Shoes",
            "tags": ["wool", "running", "bestseller"],
            "published_at": "2026-01-10T10:00:00Z",
            "updated_at": "2026-12-01T12:00:00Z",
            "variants": [
                {"id": 1, "price": "88.00", "compare_at_price": "110.00", "available": True, "sku": "WR-BLK-10"},
                {"id": 2, "price": "98.00", "compare_at_price": "110.00", "available": False, "sku": "WR-BLK-11"},
            ],
            "images": [{"src": "https://cdn.shopify.com/wool-runner.jpg"}],
        },
        {
            "id": 1002,
            "title": "Sold Out Beanie",
            "handle": "sold-out-beanie",
            "vendor": "Allbirds",
            "product_type": "Accessories",
            "tags": "winter, hat",
            "variants": [
                {"id": 3, "price": "35.00", "compare_at_price": None, "available": False, "sku": "BN-01"},
            ],
            "images": [],
        },
    ]
}


def test_normalize_store_target() -> None:
    assert normalize_store_target("allbirds.com") == ("https://allbirds.com", "allbirds.com", None)
    assert normalize_store_target("https://www.gymshark.com/collections/mens-shirts") == (
        "https://www.gymshark.com",
        "www.gymshark.com",
        "mens-shirts",
    )


def test_scrape_shopify_store_filters_and_discount() -> None:
    def handler(req: httpx.Request) -> httpx.Response:
        if req.url.path == "/meta.json":
            return httpx.Response(200, text='{"currency":"USD"}', headers={"content-type": "application/json"})
        if req.url.path == "/products.json":
            return httpx.Response(200, text=json.dumps(SAMPLE_PRODUCTS))
        return httpx.Response(404)

    async def _run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as c:
            all_rows, err = await scrape_shopify_store("https://www.allbirds.com", c, check_dns=False)
            sale_rows, _ = await scrape_shopify_store(
                "https://www.allbirds.com", c, in_stock_only=True, on_sale_only=True, search_query="merino", check_dns=False
            )
            return all_rows, sale_rows, err

    all_rows, sale_rows, err = asyncio.run(_run())
    assert err is None
    assert len(all_rows) == 2
    assert len(sale_rows) == 1
    p = sale_rows[0]
    assert p["store"] == "allbirds.com"
    assert p["currency"] == "USD"
    assert p["price"] == 88.0
    assert p["compareAtPrice"] == 110.0
    assert p["discountPct"] == 20.0
    assert p["inStock"] is True
    assert p["availableVariants"] == 1
    assert p["totalVariants"] == 2
    assert p["skus"] == ["WR-BLK-10", "WR-BLK-11"]
