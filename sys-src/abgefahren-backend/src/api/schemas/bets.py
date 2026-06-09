from pydantic import BaseModel, Field
from datetime import datetime

class BetCreate(BaseModel):
    connection_id: int
    bet_type: str = Field(..., pattern="^(ON_TIME|LATE)$")
    stake_coins: int = Field(..., description="Only values 1, 5, 10, 20")

class BetResponse(BaseModel):
    id: int
    connection_id: int
    bet_type: str
    stake_coins: int
    placed_at: datetime

    class Config:
        from_attributes = True

class BetDetailResponse(BaseModel):
    user_id: int
    connection_id: int
    bet_type: str
    stake_coins: int
    placed_at: datetime

    class Config:
        from_attributes = True

class CompletedBetResponse(BaseModel):
    id: int
    connection_id: int
    bet_type: str
    stake_coins: int
    result: str
    placed_at: datetime

    class Config:
        from_attributes = True
