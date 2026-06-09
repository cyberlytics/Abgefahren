from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class Connection(SQLModel, table=True):
	__tablename__ = "connections"

	id: int | None = Field(default=None, primary_key=True)
	vgn_connection_id: str = Field(unique=True, index=True, nullable=False)
	origin_name: str = Field(nullable=False)
	destination_name: str = Field(nullable=False)
	departure_planned_at: datetime = Field(nullable=False)
	arrival_planned_at: datetime = Field(nullable=False)
	departure_actual_at: datetime | None = Field(default=None, nullable=True)
	arrival_actual_at: datetime | None = Field(default=None, nullable=True)
	line_name: str | None = Field(default=None, nullable=True)
	status: str = Field(default="OPEN", nullable=False)
	updated_at: datetime = Field(
		default_factory=lambda: datetime.now(timezone.utc),
		nullable=False,
	)
