# Todo: Remove this file after merge with other endpoint branches. Fixes the issue so that it runs in the backend_#3_API_connections_Endpoint branch.

from datetime import datetime

from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
	__tablename__ = "users"

	id: int | None = Field(default=None, primary_key=True)
	username: str = Field(nullable=False)
	profile_picture_base64: str | None = Field(default=None, nullable=True)
	api_key: str | None = Field(default=None, nullable=True)
	password_hash: str | None = Field(default=None, nullable=True)


class Bet(SQLModel, table=True):
	__tablename__ = "bets"

	id: int | None = Field(default=None, primary_key=True)
	user_id: int = Field(nullable=False)
	connection_id: int = Field(nullable=False, index=True)
	bet_type: str = Field(nullable=False)
	stake_coins: int = Field(nullable=False)
	placed_at: datetime = Field(nullable=False)


class CounterBet(SQLModel, table=True):
	__tablename__ = "counter_bets"

	id: int | None = Field(default=None, primary_key=True)
	base_bet_id: int = Field(nullable=False, index=True)
	user_id: int = Field(nullable=False)
	stake_coins: int = Field(nullable=False)
	placed_at: datetime = Field(nullable=False)