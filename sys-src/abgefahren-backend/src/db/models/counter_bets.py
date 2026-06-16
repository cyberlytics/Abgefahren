from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class CounterBet(SQLModel, table=True):
    __tablename__ = "counter_bets"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    base_bet_id: int = Field(foreign_key="bets.id", nullable=False)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    stake_coins: int = Field(nullable=False)
    placed_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)