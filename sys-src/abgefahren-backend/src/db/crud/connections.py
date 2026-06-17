from datetime import datetime, timezone

from sqlalchemy import case, func
from sqlmodel import Session, select

from db.models.connection_train_stations import ConnectionTrainStation
from db.models.connections import Connection
from db.models.bets import Bet


def read_connections(session: Session) -> list[Connection]:
	statement = select(Connection).order_by(Connection.departure_planned_at.asc())
	return list(session.exec(statement).all())


# Returns open future connections that have no existing bet
def read_bettable_connections(session: Session) -> list[Connection]:
	now = datetime.now(timezone.utc)
	existing_bets = select(Bet.connection_id)
	statement = (
		select(Connection)
		.where(Connection.status == "OPEN")
		.where(Connection.departure_actual_at.is_(None))
		.where(Connection.arrival_actual_at.is_(None))
		.where(Connection.departure_planned_at >= now)
		.where(Connection.id.not_in(existing_bets))
		.order_by(Connection.departure_planned_at.asc())
	)
	return list(session.exec(statement).all())


def read_connection_by_id(session: Session, connection_id: int) -> Connection | None:
	return session.get(Connection, connection_id)


# Returns the latest train station entry for a connection
def read_last_train_station(
	session: Session,
	connection_id: int,
) -> ConnectionTrainStation | None:
	statement = (
		select(ConnectionTrainStation)
		.where(ConnectionTrainStation.connection_id == connection_id)
		.order_by(
			case(
				(ConnectionTrainStation.arrival_actual_at.is_(None), 1),
				else_=0,
			).asc(),
			func.coalesce(
				ConnectionTrainStation.arrival_actual_at,
				ConnectionTrainStation.arrival_planned_at,
			).desc(),
			ConnectionTrainStation.id.desc(),
		)
	)
	return session.exec(statement).first()


def writevgn_connection(session: Session, data: dict) -> tuple[Connection, bool]:
	# Reuse an existing row when the external VGN connection id is already known.
	existing = session.exec(
		select(Connection).where(Connection.vgn_connection_id == data["vgn_connection_id"])
	).first()

	if existing:
		# Only mutable runtime fields are refreshed for an existing connection.
		existing.departure_actual_at = _parse_dt(data.get("departure_actual_at"))
		existing.arrival_actual_at = _parse_dt(data.get("arrival_actual_at"))
		existing.status = data.get("status", existing.status)
		existing.updated_at = datetime.now(timezone.utc)
		session.add(existing)
		session.commit()
		session.refresh(existing)
		return existing, False
	else:
		# Create a new connection row when this VGN id has not been seen before.
		connection = Connection(
			vgn_connection_id=data["vgn_connection_id"],
			origin_name=data["origin_name"],
			destination_name=data["destination_name"],
			departure_planned_at=_parse_dt(data["departure_planned_at"]),
			arrival_planned_at=_parse_dt(data["arrival_planned_at"]),
			departure_actual_at=_parse_dt(data.get("departure_actual_at")),
			arrival_actual_at=_parse_dt(data.get("arrival_actual_at")),
			line_name=data.get("line_name"),
			status=data.get("status", "OPEN"),
			updated_at=datetime.now(timezone.utc),
		)
		session.add(connection)
		session.commit()
		session.refresh(connection)
		return connection, True


def _parse_dt(value: str | datetime | None) -> datetime | None:
	if value is None:
		return None
	if isinstance(value, datetime):
		return value
	return datetime.fromisoformat(value)
