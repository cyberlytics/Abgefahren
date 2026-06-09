from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)
    profile_picture_base64: str | None = None

class UserResponse(BaseModel):
    username: str
    available_coins: int
    reward_coins: int
    profile_picture_base64: str | None = None

    class Config:
        from_attributes = True

class UserProfileResponse(BaseModel):
    username: str
    available_coins: int
    reward_coins: int
    bet_count: int
    counter_bets_spend_coins: int
    profile_picture_base64: str | None = None

    class Config:
        from_attributes = True

class UserPublicResponse(BaseModel):
    username: str
    profile_picture_base64: str | None = None
    reward_coins: int

    class Config:
        from_attributes = True
