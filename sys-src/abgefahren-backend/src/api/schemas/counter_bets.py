from pydantic import BaseModel, Field
from datetime import datetime

class CounterBetCreate(BaseModel):
    base_bet_id: int
    stake_coins: int = Field(..., description="Maximum 20 coins per counter bet")

class CounterBetResponse(BaseModel):
    id: int
    base_bet_id: int
    stake_coins: int
    placed_at: datetime

    class Config:
        from_attributes: True

class BetableBaseResponse(BaseModel):
    base_bet_id: int
    user_id: int
    connection_id: int
    stake_coins: int

    class Config:
        from_attribute: True

class CompletedCounterBetResponse(BaseModel):
    id: int
    base_bet_id: int
    stake_coins: int
    result: str
    placed_at: datetime

    class Config:
        from_attribute: True

