from datetime import datetime, timezone

from sqlalchemy import case, func
from sqlmodel import Session, select

from db.models.connection_train_stations import ConnectionTrainStation
from db.models.connections import Connection

# Todo: change following import to actual Bet model after merge with other endpoint branches. Fixes the issue so that it runs in the backend_#3_API_connections_Endpoint branch.
from db.runtime_models import Bet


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