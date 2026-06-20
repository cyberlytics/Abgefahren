
import re
from datetime import datetime, timedelta
from typing import Any


TRAIN_PRODUCT_SET = {"RBahn"}
REGIONAL_LINE_PREFIXES = ("RB", "RE")
EXCLUDED_LINE_PREFIXES = ("ICE", "IC", "EC", "BUS", "N", "S", "STR")


def _parse_api_datetime(raw: str | None) -> datetime | None:
	# Convert API timestamps to Python datetime objects.
    if not raw:
        return None
    return datetime.fromisoformat(raw.replace("Z", "+00:00"))


def _format_db_datetime(dt: datetime | None) -> str | None:
	# Keep the internal datetime format consistent before storing/returning it.
    if dt is None:
        return None
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def is_regional_train(departure: dict[str, Any]) -> bool:
	# Accept only RB/RE style regional train departures.
    product = (departure.get("Produkt") or "").strip()
    line_name = (departure.get("Linienname") or "").upper().strip()

    if product not in TRAIN_PRODUCT_SET:
        return False
    if line_name.startswith(EXCLUDED_LINE_PREFIXES):
        return False
    if not line_name:
        return True
    return line_name.startswith(REGIONAL_LINE_PREFIXES)



def _connection_status(now: datetime, departure_at: datetime | None, arrival_at: datetime | None) -> str:
	# Derive a connecton status from departure and arrival times.
    if departure_at and now < departure_at:
        return "OPEN"
    if arrival_at and now < arrival_at:
        return "IN_PROGRESS"
    return "ARRIVED"


def build_vgn_connection_id(departure: dict[str, Any]) -> str:
	# Build a stable id from the fields the VAG API exposes for one departure.
    return (
        f"{departure.get('Betriebstag', '')}:"
        f"{departure.get('Fahrtnummer', '')}:"
        f"{departure.get('Haltepunkt', '')}"
    )


def build_connection(
    connection_id: int,
    station_name: str,
    departure: dict[str, Any],
    now: datetime,
) -> dict[str, Any]:
	# Map one raw API departure to the simplified internal connection structure.
    departure_planned_at = _parse_api_datetime(departure.get("AbfahrtszeitSoll"))
    departure_actual_at_raw = _parse_api_datetime(departure.get("AbfahrtszeitIst"))

    if departure_planned_at is None:
        raise ValueError("Departure does not contain AbfahrtszeitSoll.")

	# Fall back to the departure timestamp if the API does not provide an arrival plan.
    arrival_planned_at = _parse_api_datetime(departure.get("AnkunftszeitSoll")) or departure_planned_at
    arrival_actual_at_raw = _parse_api_datetime(departure.get("AnkunftszeitIst"))

    departure_actual_at = departure_actual_at_raw
    arrival_actual_at = arrival_actual_at_raw

    status = _connection_status(
        now,
        departure_actual_at or departure_planned_at,
        arrival_actual_at or arrival_planned_at,
    )

    return {
        "id": connection_id,
        "vgn_connection_id": build_vgn_connection_id(departure),
        "origin_name": departure.get("Richtungstext") or departure.get("Richtung") or "Unknown",
        "destination_name": station_name,
        "departure_planned_at": _format_db_datetime(departure_planned_at),
        "arrival_planned_at": _format_db_datetime(arrival_planned_at),
        "departure_actual_at": _format_db_datetime(departure_actual_at),
        "arrival_actual_at": _format_db_datetime(arrival_actual_at),
        "line_name": departure.get("Linienname") or departure.get("Produkt") or "Unknown",
        "status": status,
        "created_at": _format_db_datetime(now),
        "updated_at": _format_db_datetime(now),
    }
