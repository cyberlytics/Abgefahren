import httpx
from config import settings

BASE_URL = "https://start.vag.de/dm"
NETWORK = "VGN"

async def get_stations(name: str) -> dict:
    async with httpx.AsyncClient() as client:
        r = await client.get(
            f"{BASE_URL}/api/v1/haltestellen/{NETWORK}",
            params={"name": name},
            headers={"Accept": "application/json"},
        )
        r.raise_for_status()
        return r.json()

async def get_departures(halt_id: str, timedelay: int = 0, timespan: int = 60, limit: int = 20) -> dict:
    async with httpx.AsyncClient() as client:
        r = await client.get(
            f"{BASE_URL}/api/v1/abfahrten/{NETWORK}/{halt_id}",
            params={
                "product": "RBahn,SBahn",
                "timedelay": timedelay,
                "timespan": timespan,
                "limitcount": limit,
            },
            headers={"Accept": "application/json"},
        )
        r.raise_for_status()
        return r.json()