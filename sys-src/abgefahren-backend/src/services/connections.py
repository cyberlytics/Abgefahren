
from datetime import datetime

from services.vag.parser import (
    build_connection,
    is_regional_train,
)
from services.vag.client import get_departures, get_stations


async def find_station(name: str) -> dict:
	# Keep station lookup simple and use the first API hit.
    result = await get_stations(name)
    stations = result.get("Haltestellen") or []
    if not stations:
        raise ValueError(f"No station found for '{name}'.")
    return stations[0]


async def fetch_connections(station_name: str = "Nürnberg Hbf", timespan: int = 360, limit: int = 100) -> list[dict]:
	# Resolve the station first so departures can be fetched by station id.
    station = await find_station(station_name)
    station_id = str(station.get("VGNKennung") or "")
    if not station_id:
        raise ValueError("Station does not contain a VGN id.")

    destination_name = station.get("Haltestellenname") or station_name
    now = datetime.now().astimezone()

    raw = await get_departures(station_id, timedelay=0, timespan=timespan, limit=limit)

    return [
		# Filter the raw API payload first, then map each departure to the internal shape.
        build_connection(i, destination_name, dep, now)
        for i, dep in enumerate(
            (d for d in (raw.get("Abfahrten") or []) if is_regional_train(d)),
            start=1,
        )
    ]


async def fetch_connection_by_id(vgn_connection_id: str, station_name: str = "Nürnberg Hbf") -> dict | None:
	# Reuse the normal fetch path and search the resulting connections by id.
    connections = await fetch_connections(station_name=station_name, timespan=1440, limit=500)
    for connection in connections:
        if connection.get("vgn_connection_id") == vgn_connection_id:
            return connection
    return None
