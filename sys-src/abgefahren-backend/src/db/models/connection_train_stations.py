from datetime import datetime

from sqlmodel import Field, SQLModel


class ConnectionTrainStation(SQLModel, table=True):
	__tablename__ = "connection_train_stations"

	id: int | None = Field(default=None, primary_key=True)
	connection_id: int = Field(foreign_key="connections.id", nullable=False, index=True)
	train_station_name: str = Field(nullable=False)
	arrival_planned_at: datetime = Field(nullable=False)
	arrival_actual_at: datetime | None = Field(default=None, nullable=True)
