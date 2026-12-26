"""Zero-proxy Norwegian B2B company & leadership extractor powered by official data.brreg.no."""
from __future__ import annotations

import asyncio
import re

import httpx

BRREG_API = "https://data.brreg.no/enhetsregisteret/api/enheter"


def _normalize_website(raw: object) -> str | None:
    s = str(raw or "").strip()
    if not s:
        return None
    if not re.match(r"^https?://", s, re.I):
        s = "https://" + s
    return s


def _clean_orgnr(raw: str) -> str:
    return re.sub(r"\D+", "", str(raw or ""))


def parse_enhet(raw: dict) -> dict:
    orgnr = str(raw.get("organisasjonsnummer") or "").strip()
    addr = raw.get("forretningsadresse") or raw.get("postadresse") or {}
    streets = [str(x).strip() for x in (addr.get("adresse") or []) if str(x).strip()]
    nace = raw.get("naeringskode1") or {}
    org_form = (raw.get("organisasjonsform") or {}).get("kode") or ""

    return {
        "orgNumber": orgnr,
        "name": str(raw.get("navn") or "").strip(),
        "orgForm": str(org_form).strip(),
        "employees": int(raw.get("antallAnsatte") or 0),
        "naceCode": nace.get("kode"),
        "naceDescription": nace.get("beskrivelse"),
        "website": _normalize_website(raw.get("hjemmeside")),
        "managingDirector": None,
        "boardChair": None,
        "city": addr.get("poststed"),
        "postalCode": addr.get("postnummer"),
        "municipality": addr.get("kommune"),
        "streetAddress": ", ".join(streets) if streets else None,
        "registeredDate": raw.get("registreringsdatoEnhetsregisteret"),
        "foundedDate": raw.get("stiftelsesdato"),
        "vatRegistered": bool(raw.get("registrertIMvaregisteret", False)),
        "bankrupt": bool(raw.get("konkurs", False)),
        "brregUrl": f"https://virksomhet.brreg.no/nb/oppslag/enheter/{orgnr}" if orgnr else "",
    }


def _extract_person_name(navn: dict | None) -> str | None:
    if not isinstance(navn, dict):
        return None
    parts = [navn.get("fornavn"), navn.get("mellomnavn"), navn.get("etternavn")]
    full = " ".join(str(p).strip() for p in parts if str(p or "").strip())
    return full or None


async def fetch_leadership(client: httpx.AsyncClient, orgnr: str) -> tuple[str | None, str | None]:
    """Return (managingDirector, boardChair) from official /enheter/{orgnr}/roller."""
    try:
        r = await client.get(f"{BRREG_API}/{orgnr}/roller")
        if r.status_code != 200:
            return None, None
        data = r.json()
    except Exception:
        return None, None

    ceo: str | None = None
    chair: str | None = None
    for grp in data.get("rollegrupper") or []:
        for role in grp.get("roller") or []:
            if role.get("fratraadt") is True:
                continue
            code = ((role.get("type") or {}).get("kode") or "").upper()
            person = role.get("person") or {}
            name = _extract_person_name(person.get("navn"))
            if not name:
                enhet = role.get("enhet") or {}
                navn_list = enhet.get("navn") or []
                name = str(navn_list[0]).strip() if isinstance(navn_list, list) and navn_list else None
            if code == "DAGL" and not ceo:
                ceo = name
            elif code == "LEDE" and not chair:
                chair = name
    return ceo, chair


async def search_brreg_companies(
    client: httpx.AsyncClient,
    *,
    name_query: str = "",
    org_numbers: list[str] | None = None,
    municipality_codes: list[str] | None = None,
    nace_codes: list[str] | None = None,
    org_forms: list[str] | None = None,
    min_employees: int = 0,
    registered_from_date: str = "",
    exclude_bankrupt: bool = True,
    include_leadership: bool = True,
    max_companies: int = 50,
    concurrency: int = 10,
) -> list[dict]:
    rows: list[dict] = []

    clean_orgs = [_clean_orgnr(o) for o in (org_numbers or []) if len(_clean_orgnr(o)) == 9]
    if not clean_orgs and name_query and re.fullmatch(r"[\d\s.-]+", name_query) and len(_clean_orgnr(name_query)) == 9:
        clean_orgs = [_clean_orgnr(name_query)]

    if clean_orgs:
        sem_org = asyncio.Semaphore(concurrency)

        async def _get_one(onr: str) -> dict | None:
            async with sem_org:
                r = await client.get(f"{BRREG_API}/{onr}")
                if r.status_code == 200:
                    return parse_enhet(r.json())
                return None

        fetched = await asyncio.gather(*(_get_one(o) for o in clean_orgs[:max_companies]))
        rows = [x for x in fetched if x is not None]
    else:
        page_size = min(100, max(10, max_companies))
        max_pages = min(25, (max_companies // page_size) + 2)

        async def _fetch_pages(base_params: dict[str, str]) -> list[dict]:
            found: list[dict] = []
            seen_local: set[str] = set()
            for page in range(max_pages):
                if len(found) >= max_companies:
                    break
                params = {**base_params, "size": str(page_size), "page": str(page)}
                r = await client.get(BRREG_API, params=params)
                if r.status_code != 200:
                    break
                payload = r.json()
                enheter = (payload.get("_embedded") or {}).get("enheter") or []
                if not enheter:
                    break
                for raw in enheter:
                    row = parse_enhet(raw)
                    if not row["orgNumber"] or row["orgNumber"] in seen_local:
                        continue
                    seen_local.add(row["orgNumber"])
                    found.append(row)
                    if len(found) >= max_companies:
                        break
                if len(enheter) < page_size:
                    break
            return found

        base_params: dict[str, str] = {}
        if name_query:
            base_params["navn"] = name_query
        if municipality_codes:
            base_params["kommunenummer"] = ",".join(c.strip() for c in municipality_codes if c.strip())
        if nace_codes:
            base_params["naeringskode"] = ",".join(c.strip() for c in nace_codes if c.strip())
        if org_forms:
            base_params["organisasjonsform"] = ",".join(c.strip().upper() for c in org_forms if c.strip())
        if min_employees > 0:
            base_params["fraAntallAnsatte"] = str(min_employees)
        if registered_from_date:
            base_params["fraRegistreringsdatoEnhetsregisteret"] = registered_from_date
        if exclude_bankrupt:
            base_params["konkurs"] = "false"
            base_params["underAvvikling"] = "false"

        rows = await _fetch_pages(base_params)
        # If a name lookup returned 0 hits because prefilled/narrow filters excluded the match, retry nationwide by name.
        has_narrow = bool(municipality_codes or nace_codes or org_forms or min_employees > 0 or registered_from_date)
        if not rows and name_query and has_narrow:
            broad_params: dict[str, str] = {"navn": name_query}
            if exclude_bankrupt:
                broad_params["konkurs"] = "false"
                broad_params["underAvvikling"] = "false"
            rows = await _fetch_pages(broad_params)

    if include_leadership and rows:
        sem = asyncio.Semaphore(concurrency)

        async def _enrich_roles(row: dict) -> None:
            async with sem:
                ceo, chair = await fetch_leadership(client, row["orgNumber"])
                row["managingDirector"] = ceo
                row["boardChair"] = chair

        await asyncio.gather(*(_enrich_roles(r) for r in rows))

    return rows[:max_companies]
