from datetime import datetime

from pydantic import BaseModel


class ConnectionResponse(BaseModel):
	connection_id: int
	origin_name: str
	destination_name: str
	departure_planned_at: datetime
	arrival_planned_at: datetime
	departure_actual_at: datetime | None
	arrival_actual_at: datetime | None
	line_name: str | None
	status: str
	updated_at: datetime


class ConnectionTrainStationResponse(BaseModel):
	id: int
	connection_id: int
	train_station_name: str
	arrival_planned_at: datetime
	arrival_actual_at: datetime | None
