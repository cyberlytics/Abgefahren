from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Bet(SQLModel, table=True):
    __tablename__ = "bets"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", nullable=False)
    connection_id: int = Field(foreign_key="connections.id", nullable=False)
    bet_type: str = Field(nullable=False)
    stake_coins: int = Field(nullable=False)
    placed_at: datetime = Field(default_factory=datetime.utcnow, nullable=False)
