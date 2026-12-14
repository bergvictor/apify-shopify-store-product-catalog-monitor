# Shopify Store Product, Price, Discount & Stock Scraper (Fast / n8n / MCP)

Zero-proxy, sub-2-second **Shopify store product catalog, live pricing, discount %, SKU, and stock availability scraper** built for e-commerce competitor monitoring, automated repricing, n8n/Make workflows, and AI shopping agents via Model Context Protocol (MCP).

> **Try 1 Shopify store free in your browser (zero signup):** [vimplement-tools.pages.dev/shopify-inspector/](https://vimplement-tools.pages.dev/shopify-inspector/) — or browse all [14 Free Live Browser Tools](https://vimplement-tools.pages.dev), then run bulk catalog, discount & stock monitoring here.

## Why use this Shopify Scraper?
- **No headless browser or proxy burn** — Queries Shopify storefront JSON endpoints directly using concurrent async HTTP with automatic `429` rate-limit backoff.
- **Instant price & discount tracking** — Extracts `price`, `compareAtPrice`, `minPrice`, `maxPrice`, calculated `discountPct`, and store `currency`.
- **Real-time inventory signals** — Reports `inStock`, `availableVariants`, `totalVariants`, and deduplicated variant `skus`.
- **Built-in filters before storage** — Filter to `inStockOnly`, `onSaleOnly`, keyword `searchQuery`, or a specific `/collections/<handle>` URL so you only pay for products you actually need.

## Example Input
```json
{
  "storeUrls": [
    "https://www.allbirds.com",
    "https://www.tentree.com"
  ],
  "maxProductsPerStore": 100,
  "inStockOnly": true,
  "onSaleOnly": false,
  "searchQuery": ""
}
```

## Example Output Item
```json
{
  "store": "tentree.com",
  "productId": 7289412345678,
  "title": "Regenerative Boreal Bear T-Shirt",
  "handle": "regenerative-boreal-bear-t-shirt",
  "url": "https://www.tentree.com/products/regenerative-boreal-bear-t-shirt",
  "vendor": "tentree",
  "productType": "T-Shirts",
  "tags": ["mens", "organic-cotton", "sale"],
  "currency": "USD",
  "price": 27.0,
  "compareAtPrice": 45.0,
  "minPrice": 27.0,
  "maxPrice": 27.0,
  "discountPct": 40.0,
  "inStock": true,
  "availableVariants": 5,
  "totalVariants": 6,
  "skus": ["TT-BEAR-S", "TT-BEAR-M", "TT-BEAR-L"],
  "imageUrl": "https://cdn.shopify.com/s/files/1/...",
  "imageCount": 4,
  "publishedAt": "2026-01-12T10:15:00-08:00",
  "updatedAt": "2026-12-01T18:22:00-08:00"
}
```

## Quickstart: n8n / Make HTTP Request Node
```json
POST https://api.apify.com/v2/acts/vimplement~shopify-store-product-catalog-monitor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN
Content-Type: application/json

{
  "storeUrls": ["https://www.allbirds.com", "https://www.tentree.com"],
  "maxProductsPerStore": 50,
  "onSaleOnly": true
}
```

## Quickstart: AI Agents (Apify MCP Server)
Connect directly to Claude Desktop, Cursor, or any MCP client:
- Server URL: `https://mcp.apify.com/?actors=vimplement/shopify-store-product-catalog-monitor`

## Fair Pay-Per-Event Pricing
- **`$0.001` per extracted product** (`$1.00` per 1,000 products)
- **`$0.001` Actor start fee**
- Failed or unreachable stores are never charged for products.

## FAQ
**Can I scrape a specific Shopify collection instead of the whole store?**
Yes — pass any collection URL like `https://example.com/collections/mens-sale` in `storeUrls`, and the Actor queries `/collections/mens-sale/products.json` automatically.

**Does this work with custom headless storefronts that disable `/products.json`?**
This Actor targets standard Shopify storefronts exposing `/products.json` (which covers the vast majority of DTC Shopify stores). Stores that block or disable `/products.json` are logged as failed and incur `$0` product charges.

## More Fast Zero-Proxy Actors by vimplement
- [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) — B2B emails, phones, ad pixels & tech stack (`$5/1k`).
- [B2B Email Verifier: MX, SPF, DMARC & Provider Check](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) — Verify cold email lists with Google/M365/Proofpoint detection (`$3/1k`).
- [Norway Brreg B2B Company & CEO Registry Scraper](https://apify.com/vimplement/norway-brreg-company-lead-registry-scraper) — Official Norwegian companies, new startups & CEO roles (`$5/1k`).
- [Website & Docs to LLM Markdown RAG Crawler](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) — Clean `llms.txt` & sitemap RAG Markdown chunks (`$2/1k`).
- [Free Live Shopify Store Inspector (Browser)](https://vimplement-tools.pages.dev/shopify-inspector/) — Test 1 Shopify store live in your browser with zero signup.
- [PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown) — OCR + clean document conversion.
- [Career Site Job Scraper](https://apify.com/vimplement/career-site-jobs) — Direct ATS career page job extractor.
- [AI Search (GEO) & llms.txt Readiness Auditor](https://apify.com/vimplement/ai-search-geo-llms-txt-readiness-auditor) — Audit `robots.txt` AI bots (`GPTBot`, `ClaudeBot`, `PerplexityBot`), `/llms.txt`, `sitemap.xml`, Schema.org & 0–100 GEO score (`$5/1k`).
- [Podcast Host Email, RSS Feed & Episode Scraper](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) — Zero-proxy Apple Podcasts & RSS host `<itunes:email>`, active status, sponsors, MP3 & transcripts (`$5/1k`).
- [15 Free n8n Workflows & MCP Configs](https://github.com/bergvictor/vimplement-mcp-toolkit) — Ready-to-import n8n workflows & Claude/Cursor MCP configs for all [16+ Zero-Proxy Apify APIs](https://apify.com/vimplement).
- [14 Free Live Browser Tools](https://vimplement-tools.pages.dev) — Zero-signup browser tools across all vimplement data pipelines.

> **Need a custom Slack/HubSpot/Clay daily alert pipeline?** Book a $299 flat 48h setup: https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation
