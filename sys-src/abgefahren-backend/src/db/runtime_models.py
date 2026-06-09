# Todo: Remove this file after merge with other endpoint branches. Fixes the issue so that it runs in the backend_#3_API_connections_Endpoint branch.

from datetime import datetime

from sqlmodel import Field, SQLModel

class CounterBet(SQLModel, table=True):
	__tablename__ = "counter_bets"

	id: int | None = Field(default=None, primary_key=True)
	base_bet_id: int = Field(nullable=False, index=True)
	user_id: int = Field(nullable=False)
	stake_coins: int = Field(nullable=False)
	placed_at: datetime = Field(nullable=False)