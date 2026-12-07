"""Apify Actor entry point for Norway Brreg B2B Company & CEO Registry Scraper."""
from __future__ import annotations

import httpx
from apify import Actor

from .brreg import search_brreg_companies

HEADERS = {
    "Accept": "application/json",
    "User-Agent": "Mozilla/5.0 (compatible; NorwayBrregLeadRegistry/1.0; +https://apify.com/vimplement)",
}


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        name_query = str(inp.get("nameQuery") or "").strip()
        org_numbers = [str(x).strip() for x in (inp.get("orgNumbers") or []) if str(x).strip()]
        municipality_codes = [str(x).strip() for x in (inp.get("municipalityCodes") or []) if str(x).strip()]
        nace_codes = [str(x).strip() for x in (inp.get("naceCodes") or []) if str(x).strip()]
        org_forms = [str(x).strip() for x in (inp.get("orgForms") or []) if str(x).strip()]
        min_employees = max(0, int(inp.get("minEmployees", 0)))
        registered_from = str(inp.get("registeredFromDate") or "").strip()
        exclude_bankrupt = bool(inp.get("excludeBankrupt", True))
        include_leadership = bool(inp.get("includeLeadership", True))
        max_companies = max(1, min(2000, int(inp.get("maxCompanies", 50))))

        async with httpx.AsyncClient(headers=HEADERS, timeout=18.0) as client:
            rows = await search_brreg_companies(
                client,
                name_query=name_query,
                org_numbers=org_numbers,
                municipality_codes=municipality_codes,
                nace_codes=nace_codes,
                org_forms=org_forms,
                min_employees=min_employees,
                registered_from_date=registered_from,
                exclude_bankrupt=exclude_bankrupt,
                include_leadership=include_leadership,
                max_companies=max_companies,
            )

        if rows:
            await Actor.push_data(rows)
            try:
                await Actor.charge(event_name="company-extracted", count=len(rows))
            except Exception:
                pass

        stats = {
            "pushed": len(rows),
            "withWebsite": sum(1 for r in rows if r.get("website")),
            "withCeo": sum(1 for r in rows if r.get("managingDirector")),
        }
        await Actor.set_value("OUTPUT", stats)
