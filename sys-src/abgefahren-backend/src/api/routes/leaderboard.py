from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlmodel import Session

from api.schemas.leaderboard import LeaderboardEntryResponse
from db.base import get_session
from db.crud.auth import get_user_by_api_key
from db.crud.leaderboard import read_leaderboard
from db.models.users import User


router = APIRouter(prefix="/leaderboard", tags=["leaderboard"])


def get_current_user(
	session: Annotated[Session, Depends(get_session)],
	x_api_key: str | None = Header(None, alias="X-API-KEY"),
) -> User:
	if not x_api_key:
		raise HTTPException(
			status_code=status.HTTP_401_UNAUTHORIZED,
			detail="API key is missing or invalid",
		)

	user = get_user_by_api_key(session, x_api_key)

	if not user:
		raise HTTPException(
			status_code=status.HTTP_401_UNAUTHORIZED,
			detail="API key is missing or invalid",
		)

	return user


@router.get("", response_model=list[LeaderboardEntryResponse])
def get_leaderboard(
	session: Annotated[Session, Depends(get_session)],
	current_user: Annotated[User, Depends(get_current_user)],
):
	users = read_leaderboard(session)
	return [
		LeaderboardEntryResponse(rank=index, user_id=user.id)
		for index, user in enumerate(users, start=1)
		if user.id is not None
	]