from typing import Annotated

from fastapi import APIRouter, Depends
from sqlmodel import Session

from api.schemas.leaderboard import LeaderboardEntryResponse
from db.base import get_session
from db.crud.leaderboard import read_leaderboard


router = APIRouter(prefix="/leaderboard", tags=["leaderboard"])


@router.get("", response_model=list[LeaderboardEntryResponse])
def get_leaderboard(session: Annotated[Session, Depends(get_session)]):
	# TODO: Verify API key
	users = read_leaderboard(session)
	return [
		LeaderboardEntryResponse(rank=index, user_id=user.id)
		for index, user in enumerate(users, start=1)
		if user.id is not None
	]