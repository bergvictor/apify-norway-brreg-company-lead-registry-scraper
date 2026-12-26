import asyncio
import json
from pathlib import Path

import httpx

from src.brreg import search_brreg_companies


def test_search_brreg_companies_parses_enheter_and_roles():
    def handler(req: httpx.Request) -> httpx.Response:
        if req.url.path.endswith("/roller"):
            return httpx.Response(200, json={
                "rollegrupper": [{
                    "roller": [
                        {"type": {"kode": "DAGL"}, "person": {"navn": {"fornavn": "Ola", "etternavn": "Nordmann"}}},
                        {"type": {"kode": "LEDE"}, "person": {"navn": {"fornavn": "Kari", "etternavn": "Hansen"}}},
                    ]
                }]
            })
        return httpx.Response(200, json={
            "_embedded": {
                "enheter": [{
                    "organisasjonsnummer": "912345678",
                    "navn": "OSLO AI LABS AS",
                    "organisasjonsform": {"kode": "AS"},
                    "antallAnsatte": 18,
                    "naeringskode1": {"kode": "62.010", "beskrivelse": "Programmeringstjenester"},
                    "hjemmeside": "osloailabs.no",
                    "forretningsadresse": {"poststed": "OSLO", "postnummer": "0150", "kommune": "OSLO", "adresse": ["Storgata 1"]},
                    "registreringsdatoEnhetsregisteret": "2026-01-10",
                    "registrertIMvaregisteret": True,
                    "konkurs": False,
                }]
            }
        })

    async def _run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as c:
            return await search_brreg_companies(c, municipality_codes=["0301"], max_companies=5)

    rows = asyncio.run(_run())
    assert len(rows) == 1
    assert rows[0]["orgNumber"] == "912345678"
    assert rows[0]["website"] == "https://osloailabs.no"
    assert rows[0]["managingDirector"] == "Ola Nordmann"
    assert rows[0]["boardChair"] == "Kari Hansen"


def test_name_query_retries_broad_when_narrow_filters_yield_zero():
    seen_params: list[dict[str, str]] = []

    def handler(req: httpx.Request) -> httpx.Response:
        if req.url.path.endswith("/roller"):
            return httpx.Response(200, json={"rollegrupper": []})
        params = dict(req.url.params)
        seen_params.append(params)
        if "kommunenummer" in params or "naeringskode" in params or "organisasjonsform" in params:
            return httpx.Response(200, json={})
        return httpx.Response(200, json={
            "_embedded": {
                "enheter": [{
                    "organisasjonsnummer": "923609016",
                    "navn": "EQUINOR ASA",
                    "organisasjonsform": {"kode": "ASA"},
                    "antallAnsatte": 21000,
                    "forretningsadresse": {"poststed": "STAVANGER", "postnummer": "4035", "kommune": "STAVANGER"},
                    "konkurs": False,
                }]
            }
        })

    async def _run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as c:
            return await search_brreg_companies(
                c,
                name_query="Equinor",
                municipality_codes=["0301"],
                nace_codes=["62.100"],
                org_forms=["AS"],
                min_employees=10,
                max_companies=10,
            )

    rows = asyncio.run(_run())
    assert len(rows) == 1
    assert rows[0]["name"] == "EQUINOR ASA"
    assert rows[0]["orgNumber"] == "923609016"
    assert len(seen_params) == 2
    assert "kommunenummer" in seen_params[0]
    assert seen_params[1]["navn"] == "Equinor"
    assert "kommunenummer" not in seen_params[1]
    assert "naeringskode" not in seen_params[1]


def test_name_query_accepts_9_digit_orgnr_directly():
    def handler(req: httpx.Request) -> httpx.Response:
        if req.url.path.endswith("/enheter/923609016"):
            return httpx.Response(200, json={
                "organisasjonsnummer": "923609016",
                "navn": "EQUINOR ASA",
                "organisasjonsform": {"kode": "ASA"},
                "antallAnsatte": 21000,
            })
        if req.url.path.endswith("/roller"):
            return httpx.Response(200, json={"rollegrupper": []})
        return httpx.Response(404)

    async def _run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as c:
            return await search_brreg_companies(c, name_query="923 609 016", municipality_codes=["0301"])

    rows = asyncio.run(_run())
    assert len(rows) == 1
    assert rows[0]["orgNumber"] == "923609016"
    assert rows[0]["name"] == "EQUINOR ASA"


def test_input_schema_avoids_zero_result_defaults():
    schema = json.loads((Path(__file__).resolve().parents[1] / ".actor" / "input_schema.json").read_text(encoding="utf-8"))
    props = schema["properties"]
    assert "Oslo" in schema["description"]
    assert props["minEmployees"]["default"] == 0
    assert "prefill" not in props["minEmployees"]
    assert props["naceCodes"]["prefill"] == []
    assert props["orgForms"]["prefill"] == []
    assert props["municipalityCodes"]["prefill"] == ["0301"]
    assert props["municipalityCodes"]["default"] == []
    assert props["maxCompanies"]["prefill"] == 10
