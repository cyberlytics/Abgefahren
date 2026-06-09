from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from api.schemas.connections import (
	ConnectionResponse,
	ConnectionTrainStationResponse,
)
from db.base import get_session
from db.crud.connections import (
	read_bettable_connections,
	read_connection_by_id,
	read_connections,
	read_last_train_station,
)


router = APIRouter(prefix="/connections", tags=["connections"])


@router.get("", response_model=list[ConnectionResponse])
def get_connections(session: Annotated[Session, Depends(get_session)]):
	# TODO: Verify API key
	connections = read_connections(session)
	return [
		ConnectionResponse(
			connection_id=connection.id,
			origin_name=connection.origin_name,
			destination_name=connection.destination_name,
			departure_planned_at=connection.departure_planned_at,
			arrival_planned_at=connection.arrival_planned_at,
			departure_actual_at=connection.departure_actual_at,
			arrival_actual_at=connection.arrival_actual_at,
			line_name=connection.line_name,
			status=connection.status,
			updated_at=connection.updated_at,
		)
		for connection in connections
	]


@router.get("/betable", response_model=list[ConnectionResponse])
def get_bettable_connections(session: Annotated[Session, Depends(get_session)]):
	# TODO: Verify API key and filter bettable connections for the current user
	connections = read_bettable_connections(session)
	return [
		ConnectionResponse(
			connection_id=connection.id,
			origin_name=connection.origin_name,
			destination_name=connection.destination_name,
			departure_planned_at=connection.departure_planned_at,
			arrival_planned_at=connection.arrival_planned_at,
			departure_actual_at=connection.departure_actual_at,
			arrival_actual_at=connection.arrival_actual_at,
			line_name=connection.line_name,
			status=connection.status,
			updated_at=connection.updated_at,
		)
		for connection in connections
	]


@router.get("/{connection_id}", response_model=ConnectionResponse)
def get_connection(
	session: Annotated[Session, Depends(get_session)],
	connection_id: int,
):
	# TODO: Verify the API key
	connection = read_connection_by_id(session, connection_id)
	if not connection:
		raise HTTPException(
			status_code=status.HTTP_404_NOT_FOUND,
			detail="Connection not found",
		)
	return ConnectionResponse(
		connection_id=connection.id,
		origin_name=connection.origin_name,
		destination_name=connection.destination_name,
		departure_planned_at=connection.departure_planned_at,
		arrival_planned_at=connection.arrival_planned_at,
		departure_actual_at=connection.departure_actual_at,
		arrival_actual_at=connection.arrival_actual_at,
		line_name=connection.line_name,
		status=connection.status,
		updated_at=connection.updated_at,
	)


@router.get(
	"/{connection_id}/last-train-station",
	response_model=ConnectionTrainStationResponse,
)
def get_last_train_station(
	session: Annotated[Session, Depends(get_session)],
	connection_id: int,
):
	# TODO: Verify API key
	connection = read_connection_by_id(session, connection_id)
	if not connection:
		raise HTTPException(
			status_code=status.HTTP_404_NOT_FOUND,
			detail="Connection not found",
		)

	train_station = read_last_train_station(session, connection_id)
	if not train_station:
		raise HTTPException(
			status_code=status.HTTP_404_NOT_FOUND,
			detail="Station information not found",
		)

	return ConnectionTrainStationResponse(
		id=train_station.id,
		connection_id=train_station.connection_id,
		train_station_name=train_station.train_station_name,
		arrival_planned_at=train_station.arrival_planned_at,
		arrival_actual_at=train_station.arrival_actual_at,
	)