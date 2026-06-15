import httpx

BASE_URL = "https://start.vag.de/dm"
NETWORK = "VGN"
HEADERS = {"Accept": "application/json", "User-Agent": "abgefahren-backend/1.0"}


async def get_stations(name: str) -> dict:
	# Resolve a free-text station name to API station candidates.
    async with httpx.AsyncClient() as client:
        r = await client.get(
            f"{BASE_URL}/api/v1/haltestellen/{NETWORK}",
            params={"name": name},
            headers=HEADERS,
            timeout=20,
        )
        r.raise_for_status()
        return r.json()


async def get_departures(halt_id: str, timedelay: int = 0, timespan: int = 60, limit: int = 20) -> dict:
	# Fetch raw departures for one station id within the requested time window.
    async with httpx.AsyncClient() as client:

        r = await client.get(
            f"{BASE_URL}/api/v1/abfahrten/{NETWORK}/{halt_id}",
            params={
				# The backend only wants regional train products from the API.
                "product": "RBahn",
                "timedelay": timedelay,
                "timespan": timespan,
                "limitcount": limit,
            },
            headers=HEADERS,
            timeout=20,
        )
        r.raise_for_status()
        return r.json()
