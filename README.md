# Norway Brreg B2B Company, Newly Registered & CEO Registry Scraper (n8n / MCP)

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/H3z3sIRkDQ4/maxresdefault.jpg)](https://youtu.be/H3z3sIRkDQ4)
> **Watch the live walkthrough:** [Norway Brreg B2B Companies & CEO Scraper API ($5/1k | data.brreg.no n8n + MCP Demo)](https://youtu.be/H3z3sIRkDQ4)

Fast, zero-proxy **Norwegian B2B company & leadership lead extractor** powered directly by Norway's official **Brønnøysundregistrene (`data.brreg.no`)** registry — pull verified `AS`/`ASA`/`ENK` companies with **CEO (`Daglig leder`) & Board Chair (`Styrets leder`)** roles for **n8n, Clay, HubSpot, and MCP AI agents** at **`$5 / 1,000` companies** (`$0.005/company`, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free Norway Brreg Company & CEO Lookup](https://vimplement-tools.pages.dev/norway-brreg-lookup/)
> - **BOFU Comparison & Guide:** [B2B Lead Enrichment & RAG API Suite (vs Clay & Apollo)](https://vimplement-tools.pages.dev/b2b-lead-enrichment-rag-api/) · [Claude Code MCP Data APIs Guide](https://vimplement-tools.pages.dev/guides/claude-code-mcp-data-apis/)
> - **Ecosystem & Setup:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Done-For-You 48h Pipeline Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/?preset=b2b)

## Why Use This API vs Proff Forvalt, Vainu & Dun & Bradstreet Norway

| Feature | This Actor (`vimplement`) | Proff Forvalt | Vainu | Dun & Bradstreet Norway |
| --- | --- | --- | --- | --- |
| **Pricing** | **`$5 / 1,000` companies** (`$0.005/company`, `$0/mo`) | `~NOK 12,490+/yr` business tier | `~€3,500–€4,500+/yr` annual plan | Custom enterprise annual contract |
| **Data Source** | **Live official `data.brreg.no` + `/roller` API** | Aggregated portal & credit DB | Cached Nordic company index | Proprietary enterprise DB |
| **CEO & Board Roles** | **Included (`managingDirector` + `boardChair`)** | Included (export limits apply) | Add-on / tier-dependent | Tier & module-dependent |
| **Startup & NACE Filters** | **`registeredFromDate`, SN2025 NACE, city, `orgForms`** | Saved portal lists | CRM sync & trigger modules | Sales-quoted API filters |
| **Contract & API Access** | **Self-serve, zero contract, no API key needed** | Annual plan; API custom-quoted | Annual seats + onboarding | Sales-assisted enterprise API |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + MIT n8n workflows) | No native MCP | CRM connectors / no native MCP | Enterprise REST / no native MCP |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "norway-brreg-registry": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/norway-brreg-company-lead-registry-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~norway-brreg-company-lead-registry-scraper/run-sync-get-dataset-items`
- **Done-For-You 48h Nordic B2B Pipeline (`$299` flat):** [Get daily new-AS alerts + CEO enrichment wired into HubSpot, Clay, Slack, or n8n](https://vimplement-tools.pages.dev/dfy-setup/?preset=b2b) — `$0` retainer.

## Why use this instead of expensive Nordic B2B subscriptions?
- **Official Norwegian government registry data** — Zero scraping fragility, zero proxy cost, sub-2-second response.
- **High-intent B2B trigger filtering** — Use `registeredFromDate` to pull every new `AS` founded this week in Oslo (`0301`), Bergen (`4601`), Trondheim (`5001`), or Stavanger (`1103`).
- **Automatic CEO & Board Chair enrichment** — Reads official `/roller` data so you get decision-maker names alongside `orgNumber`, `employees`, `naceCode`, `website`, `city`, and `vatRegistered`.
- **Two-step Nordic outbound pipeline** — Pipe the extracted `website` domains straight into our [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) and [B2B Email Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier)!

## Example Input
```json
{
  "municipalityCodes": ["0301"],
  "naceCodes": ["62.100"],
  "orgForms": ["AS"],
  "minEmployees": 10,
  "excludeBankrupt": true,
  "includeLeadership": true,
  "maxCompanies": 50
}
```

## Example Output Item
```json
{
  "orgNumber": "912345678",
  "name": "NORDIC TECH SOLUTIONS AS",
  "orgForm": "AS",
  "employees": 24,
  "naceCode": "62.010",
  "naceDescription": "Programmeringstjenester",
  "website": "https://nordictech.no",
  "managingDirector": "Ola Nordmann",
  "boardChair": "Kari Nordmann",
  "city": "OSLO",
  "postalCode": "0150",
  "municipality": "OSLO",
  "registeredDate": "2024-03-14",
  "vatRegistered": true,
  "bankrupt": false,
  "brregUrl": "https://virksomhet.brreg.no/nb/oppslag/enheter/912345678"
}
```

## Fair Pay-Per-Event Pricing
- **`$0.005` per extracted company** (`$5.00` per 1,000 verified Norwegian companies with CEO & Board Chair enrichment)
- **`$0.001` Actor start fee**

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [Free Norway Brreg + CEO Lookup](https://vimplement-tools.pages.dev/norway-brreg-lookup/).
- **Done-For-You 48h Pipeline Setup (`$299` flat):** [Book a custom Slack / HubSpot / Clay / n8n setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=b2b) — live in 48 hours, fixed price, no retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) — Enrich websites with emails, phones, ad pixels & tech stack (`$5/1k`).
- [B2B Email Verifier: MX, SPF, DMARC & Provider Check](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) — Verify scraped B2B emails before sending (`$3/1k`).
- [Website & Docs to LLM Markdown RAG Crawler](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) — Clean `llms.txt` & sitemap RAG Markdown (`$2/1k`).
- [Shopify Store Product, Price, Discount & Stock Scraper](https://apify.com/vimplement/shopify-store-product-catalog-monitor) — Fast DTC price & stock monitor (`$1/1k`).
- [PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown) — OCR + clean document conversion.
- [Career Site Job Scraper](https://apify.com/vimplement/career-site-jobs) — Direct ATS career page job extractor.
- [AI Search (GEO) & llms.txt Readiness Auditor](https://apify.com/vimplement/ai-search-geo-llms-txt-readiness-auditor) — Audit `robots.txt` AI bots (`GPTBot`, `ClaudeBot`, `PerplexityBot`), `/llms.txt`, `sitemap.xml`, Schema.org & 0–100 GEO score (`$5/1k`).
- [Podcast Host Email, RSS Feed & Episode Scraper](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) — Zero-proxy Apple Podcasts & RSS host `<itunes:email>`, active status, sponsors, MP3 & transcripts (`$5/1k`).
- [Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement) — Nordic B2B registries, EU TED tenders, ATS jobs, PDF/OCR Markdown, SEC EDGAR, CISA KEV, USASpending, SAM.gov, Federal Register, OpenFDA & ClinicalTrials.
