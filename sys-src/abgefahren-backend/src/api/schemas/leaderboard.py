from pydantic import BaseModel


class LeaderboardEntryResponse(BaseModel):
	rank: int
	user_id: int
