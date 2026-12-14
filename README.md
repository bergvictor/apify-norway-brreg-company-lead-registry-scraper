# Norway Brreg B2B Company, Newly Registered & CEO Registry Scraper (n8n / MCP)

> **Try live Norway Brreg + CEO lookup free in your browser (zero signup):** https://vimplement-tools.pages.dev/norway-brreg-lookup/

Fast, zero-proxy **Norwegian B2B company & leadership lead extractor** powered directly by Norway's official public **Brønnøysundregistrene (`data.brreg.no`)** registry. Pull verified Norwegian `AS`/`ASA`/`ENK` companies filtered by city/municipality, NACE industry, headcount, or **freshly registered startups** — complete with **CEO (`Daglig leder`) & Board Chair (`Styrets leder`)** names ready for **n8n, Clay, HubSpot, and AI MCP agents**.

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

## Quickstart: AI Agents (Apify MCP Server)
- Server URL: `https://mcp.apify.com/?actors=vimplement/norway-brreg-company-lead-registry-scraper`

## Fair Pay-Per-Event Pricing
- **`$0.005` per extracted company** (`$5.00` per 1,000 verified Norwegian companies with CEO & Board Chair enrichment)
- **`$0.001` Actor start fee**

## More Fast Zero-Proxy Actors by vimplement
- [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) — Enrich websites with emails, phones, ad pixels & tech stack (`$5/1k`).
- [B2B Email Verifier: MX, SPF, DMARC & Provider Check](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) — Verify scraped B2B emails before sending (`$3/1k`).
- [Website & Docs to LLM Markdown RAG Crawler](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) — Clean `llms.txt` & sitemap RAG Markdown (`$2/1k`).
- [Shopify Store Product, Price, Discount & Stock Scraper](https://apify.com/vimplement/shopify-store-product-catalog-monitor) — Fast DTC price & stock monitor (`$1/1k`).
- [PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown) — OCR + clean document conversion.
- [Career Site Job Scraper](https://apify.com/vimplement/career-site-jobs) — Direct ATS career page job extractor.
- [AI Search (GEO) & llms.txt Readiness Auditor](https://apify.com/vimplement/ai-search-geo-llms-txt-readiness-auditor) — Audit `robots.txt` AI bots (`GPTBot`, `ClaudeBot`, `PerplexityBot`), `/llms.txt`, `sitemap.xml`, Schema.org & 0–100 GEO score (`$5/1k`).
- [Podcast Host Email, RSS Feed & Episode Scraper](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) — Zero-proxy Apple Podcasts & RSS host `<itunes:email>`, active status, sponsors, MP3 & transcripts (`$5/1k`).
- [15 Free n8n Workflows & MCP Configs](https://github.com/bergvictor/vimplement-mcp-toolkit) — Ready-to-import n8n workflows & Claude/Cursor MCP configs for all [16+ Zero-Proxy Apify APIs](https://apify.com/vimplement).
- [14 Free Live Browser Tools](https://vimplement-tools.pages.dev) — Zero-signup browser tools across all vimplement data pipelines.

> **Need a custom Slack/HubSpot/Clay daily alert pipeline?** Book a $299 flat 48h setup: https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation
