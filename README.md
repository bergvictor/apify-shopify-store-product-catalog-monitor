# Shopify Store Product, Price, Discount & Stock Scraper (Fast / n8n / MCP)

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/g1dDGvcyehY/maxresdefault.jpg)](https://youtu.be/g1dDGvcyehY)
> **Watch the live walkthrough:** [Shopify Store Product, Price, Discount & Stock Scraper ($1/1k | n8n + MCP Demo)](https://youtu.be/g1dDGvcyehY)

Zero-proxy, sub-2-second **Shopify store product catalog, live pricing, discount %, SKU, and stock availability scraper** built for e-commerce competitor monitoring, automated repricing, n8n/Make workflows, and AI shopping agents via **Model Context Protocol (MCP)** — priced at **`$1 / 1,000` products** (`$0.001/product`, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free Shopify Store Product, Price & Stock Inspector](https://vimplement-tools.pages.dev/shopify-inspector/)
> - **Zero-Setup Competitor Dashboard:** Want a browser dashboard with saved multi-currency price, discount & stockout diffs? Try **[StoreWatch](https://storewatch-app.pages.dev)** (2 stores free).
> - **BOFU Comparison & Guide:** [B2B Lead Enrichment & RAG API Suite](https://vimplement-tools.pages.dev/b2b-lead-enrichment-rag-api/) · [Claude Code MCP Data APIs Guide](https://vimplement-tools.pages.dev/guides/claude-code-mcp-data-apis/)
> - **Ecosystem & Setup:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Done-For-You 48h Pipeline Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/)

## Why Use This API vs Koala Inspector, Particl & Prisync

| Feature | This Actor (`vimplement`) | Koala Inspector (`$22/mo`) | Particl (`$250–$1,000/mo`) | Prisync (`$99–$399/mo`) |
| --- | --- | --- | --- | --- |
| **Pricing** | **`$1 / 1,000` products** (`$0.001/product`, `$0/mo`) | `$22/mo` (220 tokens, up to 50 shops) | `$250–$1,000/mo` (5–10+ competitors) | `$99–$399/mo` (100–5,000 SKUs) |
| **Delivery Mode** | **Zero-proxy async HTTP API (512 MB RAM)** | Chrome extension (manual UI) | Web dashboard & CSV exports | SaaS portal (API is paid add-on) |
| **Live Price & Stock** | **`price`, `compareAtPrice`, `discountPct`, `inStock`, SKUs** | Store overview & product list | Tracked brand benchmarks | Scheduled competitor price checks |
| **Pre-Billing Filters** | **`inStockOnly`, `onSaleOnly`, `searchQuery`, `/collections/*`** | Token-based per lookup | Fixed tracked competitor quota | Fixed SKU tier quota |
| **Failed / Blocked Stores** | **`$0` product charge** | Token / plan quota | Flat monthly fee | Flat monthly fee |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + MIT n8n workflows) | No | No | REST API (+20% plan fee) |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "shopify-catalog-monitor": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/shopify-store-product-catalog-monitor",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~shopify-store-product-catalog-monitor/run-sync-get-dataset-items`
- **Done-For-You 48h E-Commerce Pipeline (`$299` flat):** [Get competitor price, discount & stock alerts wired into Slack, Sheets, HubSpot, or n8n](https://vimplement-tools.pages.dev/dfy-setup/) — `$0` retainer.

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

## Fair Pay-Per-Event Pricing
- **`$0.001` per extracted product** (`$1.00` per 1,000 products)
- **`$0.001` Actor start fee**
- Failed or unreachable stores are never charged for products.

## FAQ
**Can I scrape a specific Shopify collection instead of the whole store?**
Yes — pass any collection URL like `https://example.com/collections/mens-sale` in `storeUrls`, and the Actor queries `/collections/mens-sale/products.json` automatically.

**Does this work with custom headless storefronts that disable `/products.json`?**
This Actor targets standard Shopify storefronts exposing `/products.json` (which covers the vast majority of DTC Shopify stores). Stores that block or disable `/products.json` are logged as failed and incur `$0` product charges.

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [Free Shopify Store Inspector](https://vimplement-tools.pages.dev/shopify-inspector/).
- **Done-For-You 48h Pipeline Setup (`$299` flat):** [Book a custom Slack / HubSpot / Clay / n8n setup](https://vimplement-tools.pages.dev/dfy-setup/) — live in 48 hours, fixed price, no retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) — B2B emails, phones, ad pixels & tech stack (`$5/1k`).
- [B2B Email Verifier: MX, SPF, DMARC & Provider Check](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) — Verify cold email lists with Google/M365/Proofpoint detection (`$3/1k`).
- [Norway Brreg B2B Company & CEO Registry Scraper](https://apify.com/vimplement/norway-brreg-company-lead-registry-scraper) — Official Norwegian companies, new startups & CEO roles (`$5/1k`).
- [Website & Docs to LLM Markdown RAG Crawler](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) — Clean `llms.txt` & sitemap RAG Markdown chunks (`$2/1k`).
- [Free Live Shopify Store Inspector (Browser)](https://vimplement-tools.pages.dev/shopify-inspector/) — Test 1 Shopify store live in your browser with zero signup.
- [PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown) — OCR + clean document conversion.
- [Career Site Job Scraper](https://apify.com/vimplement/career-site-jobs) — Direct ATS career page job extractor.
- [AI Search (GEO) & llms.txt Readiness Auditor](https://apify.com/vimplement/ai-search-geo-llms-txt-readiness-auditor) — Audit `robots.txt` AI bots (`GPTBot`, `ClaudeBot`, `PerplexityBot`), `/llms.txt`, `sitemap.xml`, Schema.org & 0–100 GEO score (`$5/1k`).
- [Podcast Host Email, RSS Feed & Episode Scraper](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) — Zero-proxy Apple Podcasts & RSS host `<itunes:email>`, active status, sponsors, MP3 & transcripts (`$5/1k`).
- [Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement) — E-commerce, B2B lead gen, ATS jobs, PDF/OCR Markdown, SEC EDGAR, CISA KEV, USASpending, SAM.gov, Federal Register, OpenFDA, EU TED & ClinicalTrials.
