
import asyncio
import logging
from datetime import datetime, timezone

from sqlmodel import Session

from db.base import engine
from db.crud.connections import writevgn_connection
from services.connections import fetch_connections
from config import settings

# Reuse uvicorn's logger so sync messages appear in the server console.
logger = logging.getLogger("uvicorn.error")

# Stations that are synced on every background cycle.
STATIONS = [
    "Nürnberg Hbf",         # haltid: 510
    "Nürnberg Ost",         # haltid: 1310
    "Nürnberg-Erlenstegen", # haltid: 1311
    "Nürnberg Nordost",     # haltid: 1335
    "Fürth Hauptbahnhof"    # haltid: 2110
]


async def sync_connections_once() -> None:
    # Run one sync pass for all configured stations.
    logger.info("[sync] Started at %s", datetime.now(timezone.utc).isoformat())

    for station in STATIONS:
        try:
            connections = await fetch_connections(station_name=station)
            # Only keep future departures before writing them to the database.
            now = datetime.now()
            future_connections = [
                c for c in connections
                if c.get("departure_planned_at") and
                datetime.fromisoformat(c["departure_planned_at"]) > now
            ]
            new_connections = 0
            updated_connections = 0
            with Session(engine) as session:
                for data in future_connections:
                    # Upsert each connection so repeated syncs update existing rows.
                    _, created = writevgn_connection(session, data)
                    if created:
                        new_connections += 1
                    else:
                        updated_connections += 1
            logger.info(
                "[sync] %s: %s connections found, %s new, %s updated.",
                station,
                len(future_connections),
                new_connections,
                updated_connections,
            )
        except Exception as e:
            logger.error("[sync] Error for '%s': %s", station, e)


async def start_sync_loop() -> None:
    # Keep syncing forever while the FastAPI app is running.
    while True:
        await sync_connections_once()
        # Wait for the configured interval before the next sync cycle.
        await asyncio.sleep(settings.sync_interval_seconds)