# Norway Brreg B2B Company, Newly Registered & CEO Registry Scraper (n8n / MCP)

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/H3z3sIRkDQ4/maxresdefault.jpg)](https://youtu.be/H3z3sIRkDQ4)
> **Watch the live walkthrough:** [Norway Brreg B2B Companies & CEO Scraper API ($2.50/1k | data.brreg.no n8n + MCP Demo)](https://youtu.be/H3z3sIRkDQ4)

Fast, zero-proxy **Norwegian B2B company & leadership lead extractor** powered directly by Norway's official **Brønnøysundregistrene (`data.brreg.no`)** registry — pull verified `AS`/`ASA`/`ENK` companies with **CEO (`Daglig leder`) & Board Chair (`Styrets leder`)** roles for **n8n, Clay, HubSpot, and MCP AI agents** at **`$2.50 / 1,000` companies** (`$0.0025/company` on Free; down to **`$1.50 / 1,000`** on Gold — up to 40% off, `$0.00005` start, `$0/mo` minimum).

> **Try free & prepare for Mandatory B2B EHF 3.0 law effective Jan 1, 2027:**
> - **Free Live Browser Checker (zero signup):** [Free Norway Brreg Company & CEO Lookup](https://vimplement-tools.pages.dev/norway-brreg-lookup/)
> - **Norway EHF 3.0 (Jan 1, 2027) ELMA Checker & `790 kr` Kit:** [Free Live ELMA / Peppol Lookup & Fiken / Conta / Tripletex / PowerOffice Kit](https://www.vimplement.no/ehf) · [Brreg API + ELMA EHF 2027 Python & n8n Guide](https://vimplement-tools.pages.dev/guides/norway-brreg-api-elma-ehf-2027-python-n8n/) · [`Prop. 44 L` Bulk ELMA Guide](https://vimplement-tools.pages.dev/guides/norway-ehf-2027-elma-peppol-lookup-guide/)
> - **Zero-Auth Remote MCP & `x402` Pay-Per-Call (0 API keys):** [`/api/mcp` Remote MCP (`15` live tools incl. `norway_brreg_companies`)](https://vimplement-tools.pages.dev/api/mcp) · [`x402` Base USDC (`$0.005–$0.01/call`)](https://vimplement-tools.pages.dev/x402/) · [OpenAPI 3.0.3](https://vimplement-tools.pages.dev/api/x402/openapi.json)
> - **Done-For-You 48-Hour Automation (`$499–$1,499`):** [Fixed-Price n8n / Slack / CRM / EHF 3.0 Packages](https://vimplement-tools.pages.dev/automation-packages/) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Lightweight `$299` Brreg + ELMA Async Setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=brreg)

## Why Use This API vs Proff Forvalt, Vainu & Dun & Bradstreet Norway

| Feature | This Actor (`vimplement`) | Proff Forvalt | Vainu | Dun & Bradstreet Norway |
| --- | --- | --- | --- | --- |
| **Pricing** | **`$2.50 / 1,000` companies** (`$0.0025/company`; Gold **`$1.50/1k`**, `$0.00005` start, `$0/mo`) | `~NOK 12,490+/yr` business tier | `~€3,500–€4,500+/yr` annual plan | Custom enterprise annual contract |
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

### Zero-Auth Remote MCP, x402 Base USDC & Done-For-You Automation

- **Zero-Auth Remote MCP (`15` live tools, `0` API keys):** Connect Claude Code, Cursor, or any MCP agent directly to [`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp) (`claude mcp add --transport http vimplement-remote "https://vimplement-tools.pages.dev/api/mcp"` — includes `norway_brreg_companies` + 14 live tools) or generate 1-click configs at [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/).
- **`x402` Base Mainnet USDC Pay-Per-Call (`$0.005–$0.01`, zero signup):** Query Norway Brreg directly at [`/api/x402/brreg`](https://vimplement-tools.pages.dev/api/x402/brreg) (`$0.005/call`, zero API keys) or explore all 15 endpoints at [vimplement-tools.pages.dev/x402/](https://vimplement-tools.pages.dev/x402/) and [OpenAPI 3.0.3 spec (`/api/x402/openapi.json`)](https://vimplement-tools.pages.dev/api/x402/openapi.json).
- **Done-For-You 48-Hour n8n / Slack / CRM Automation Packages (`$499–$1,499`):** Fixed-price builds shipped in 48 hours to 4 days (`$499` n8n workflow, `$999` Automated Invoice & Norway EHF 3.0 Nudge or missed-call CRM capture, `$1,499` tender/SecOps Slack router — full ownership, `$0` retainer) at [vimplement-tools.pages.dev/automation-packages/](https://vimplement-tools.pages.dev/automation-packages/), or request a lightweight [`$299` async single-Actor Brreg + ELMA preset](https://vimplement-tools.pages.dev/dfy-setup/?preset=brreg).

## Norway EHF 3.0 / ELMA 2027 Compliance Check

Under Norway's **Mandatory B2B EHF 3.0 law effective Jan 1, 2027** (`Prop. 44 L`), bookkeeping-obligated Norwegian businesses must issue electronic B2B invoices (EHF 3.0 / Peppol BIS) to other bookkeeping-obligated companies. Because every record exported by this Actor includes the verified 9-digit Brreg `organisasjonsnummer` (`orgNumber`), finance, RevOps, and ERP teams can pair Brreg company exports directly with ELMA / Peppol recipient verification before onboarding or billing:

- **Free Live ELMA / Peppol Lookup & `790 kr` Self-Serve EHF 3.0 Import Kit:** Check which Norwegian `organisasjonsnummer` customers can receive EHF invoices today (zero signup, no numbers stored), or download the `790 kr` one-time self-serve import kit for **Fiken, Conta, Tripletex, and PowerOffice** (browser-local Excel/CSV converter, step-by-step migration guides, sample files, and pre-invoice checklist) at [vimplement.no/ehf](https://www.vimplement.no/ehf).
- **Complete Python & n8n Brreg API + ELMA 2027 Guide:** End-to-end zero-dependency Python 3 and n8n walkthrough combining `data.brreg.no` companies & `/roller` CEO/Chair roles with live EHF 3.0 / ELMA 2027 checks, Remote MCP, `x402`, and Apify PPE in [How to Query Norway Brreg API & Check EHF 3.0 / ELMA 2027 Readiness in Python and n8n](https://vimplement-tools.pages.dev/guides/norway-brreg-api-elma-ehf-2027-python-n8n/) (plus our [Python Bulk ELMA Lookup & `Prop. 44 L` Reference](https://vimplement-tools.pages.dev/guides/norway-ehf-2027-elma-peppol-lookup-guide/)).
- **Done-For-You 48-Hour Brreg + EHF 3.0 Automation (`$499–$1,499`):** Wire daily new-AS alerts, CEO enrichment, and automated EHF 3.0 / ELMA invoice nudges into n8n, HubSpot, Clay, Slack, or your ERP with [Fixed-Price Automation Packages](https://vimplement-tools.pages.dev/automation-packages/) (or the [`$299` async Brreg + ELMA single-Actor setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=brreg)).

## Why use this instead of expensive Nordic B2B subscriptions?
- **Official Norwegian government registry data** — Zero scraping fragility, zero proxy cost, sub-2-second response.
- **High-intent B2B trigger filtering** — Use `registeredFromDate` to pull every new `AS` founded this week in Oslo (`0301`), Bergen (`4601`), Trondheim (`5001`), or Stavanger (`1103`).
- **Automatic CEO & Board Chair enrichment** — Reads official `/roller` data so you get decision-maker names alongside `orgNumber`, `employees`, `naceCode`, `website`, `city`, and `vatRegistered`.
- **Two-step Nordic outbound pipeline** — Pipe the extracted `website` domains straight into our [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) and [B2B Email Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier).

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
- **Actor start (`apify-actor-start`):** `$0.00005` per run (per GB memory, min 1 event)
- **Per extracted company (`company-extracted`):** includes CEO & Board Chair enrichment when enabled, with automatic Apify tier discounts up to **40% off**

| Apify Plan Tier | Per Company (`company-extracted`) | Per 1,000 Companies | Volume Discount |
| --- | --- | --- | --- |
| **FREE** | `$0.0025` | **`$2.50`** | Standard |
| **BRONZE** | `$0.0021` | **`$2.10`** | 16% off |
| **SILVER** | `$0.00175` | **`$1.75`** | 30% off |
| **GOLD / PLATINUM / DIAMOND** | `$0.0015` | **`$1.50`** | **40% off** |

> **Cost example:** Exporting `1,000` verified Norwegian `AS` companies with CEO & Board Chair roles costs **`$2.50`** on Free (or **`$1.50`** on Gold) + `$0.00005` start — vs `~NOK 12,490+/yr` on Proff Forvalt or `~€3,500+/yr` on Vainu.

## Official Global MCP Registry, Remote MCP, x402 & Automation Hubs

Connect this Actor alongside our **Zero-Auth Remote MCP (`15` live tools)**, **`x402` Base USDC agent APIs**, and **22 Live Apify APIs**:

- **Zero-Auth Remote MCP (`15` live tools, `0` API keys):** [`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp) (`norway_brreg_companies` + 14 live tools) & [Interactive MCP Config Generator](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **`x402` Base Mainnet USDC Pay-Per-Call (`$0.005–$0.01`, zero signup):** [vimplement-tools.pages.dev/x402/](https://vimplement-tools.pages.dev/x402/) & [OpenAPI 3.0.3 Spec (`/api/x402/openapi.json`)](https://vimplement-tools.pages.dev/api/x402/openapi.json) — pay `$0.005/call` directly at [`/api/x402/brreg`](https://vimplement-tools.pages.dev/api/x402/brreg) with zero signup.
- **Done-For-You 48-Hour n8n / Slack / CRM Automation Packages (`$499–$1,499`):** [vimplement-tools.pages.dev/automation-packages/](https://vimplement-tools.pages.dev/automation-packages/) — fixed-price builds delivered in 48 hours to 4 days (including `$999` Automated Invoice & Norway EHF 3.0 Nudge; `$0` retainer), plus optional [`$299` async single-Actor Brreg + ELMA setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=brreg).
- **Norway EHF 3.0 (Jan 1, 2027) & Brreg Technical Guides:** [Free ELMA Lookup & `790 kr` EHF Import Kit (`vimplement.no/ehf`)](https://www.vimplement.no/ehf) · [Norway Brreg API & ELMA EHF 2027 Python/n8n Guide](https://vimplement-tools.pages.dev/guides/norway-brreg-api-elma-ehf-2027-python-n8n/) · [B2B Lead Enrichment & RAG API Suite](https://vimplement-tools.pages.dev/b2b-lead-enrichment-rag-api/) · [Claude Code MCP Data APIs Guide](https://vimplement-tools.pages.dev/guides/claude-code-mcp-data-apis/).
- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [Free Norway Brreg + CEO Lookup](https://vimplement-tools.pages.dev/norway-brreg-lookup/).

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- [Website Contact, Ad Pixel & Tech Stack Enricher](https://apify.com/vimplement/website-contact-pixel-tech-enricher) — Enrich websites with emails, phones, ad pixels & tech stack (`$2/1k` Free, `$1.20/1k` Gold).
- [B2B Email Verifier: MX, SPF, DMARC & Provider Check](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier) — Verify scraped B2B emails before sending (`$1.50/1k` Free, `$0.90/1k` Gold).
- [Website & Docs to LLM Markdown RAG Crawler](https://apify.com/vimplement/website-to-llm-markdown-rag-crawler) — Clean `llms.txt` & sitemap RAG Markdown (`$2/1k` Free, `$1.20/1k` Gold).
- [Shopify Store Product, Price, Discount & Stock Scraper](https://apify.com/vimplement/shopify-store-product-catalog-monitor) — Fast DTC price & stock monitor (`$1/1k` Free, `$0.60/1k` Gold).
- [PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown) — OCR + clean document conversion (`$4/1k` Free, `$2.80/1k` Gold).
- [Career Site Job Scraper](https://apify.com/vimplement/career-site-jobs) — Direct ATS career page job extractor (`$2/1k` Free, `$1.40/1k` Gold).
- [AI Search (GEO) & llms.txt Readiness Auditor](https://apify.com/vimplement/ai-search-geo-llms-txt-readiness-auditor) — Audit `robots.txt` AI bots (`GPTBot`, `ClaudeBot`, `PerplexityBot`), `/llms.txt`, `sitemap.xml`, Schema.org & 0–100 GEO score (`$2/1k` Free, `$1.20/1k` Gold).
- [Podcast Host Email, RSS Feed & Episode Scraper](https://apify.com/vimplement/podcast-rss-host-email-episode-scraper) — Zero-proxy Apple Podcasts & RSS host `<itunes:email>`, active status, sponsors, MP3 & transcripts (`$2/1k` Free, `$1.20/1k` Gold).
- [Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement) — Nordic B2B registries, EU TED tenders, ATS jobs, PDF/OCR Markdown, SEC EDGAR, CISA KEV, USASpending, SAM.gov, Federal Register, OpenFDA & ClinicalTrials.
