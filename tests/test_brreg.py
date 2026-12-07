import asyncio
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
