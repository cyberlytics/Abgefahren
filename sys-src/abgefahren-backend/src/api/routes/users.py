import hashlib
from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlmodel import Session, select

from api.schemas.users import UserCreate, UserResponse, UserProfileResponse, UserPublicResponse
from db.base import get_session
from db.crud.users import read_user_by_uname, read_user_by_id, store_user
from db.models.users import User

router = APIRouter(prefix="/users", tags=["users"])

# Static placeholders until the final coin logic is defined.
DEFAULT_AVAILABLE_COINS = 50
DEFAULT_REWARD_COINS = 0
DEFAULT_BET_COUNT = 0
DEFAULT_COUNTER_BETS_SPEND_COINS = 0


def get_current_user(
    session: Annotated[Session, Depends(get_session)],
    x_api_key: str | None = Header(None, alias="X-API-KEY"),
) -> User:
    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API key is missing or invalid",
        )

    statement = select(User).where(
        (User.api_key == x_api_key) | (User.username == x_api_key)
    )
    user = session.exec(statement).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API key is missing or invalid",
        )

    return user

# Endpoint: POST /api/v1.0/users
# Public endpoint to register a new user.
# Authentication artifacts are handled outside this router.
@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(
    session: Annotated[Session, Depends(get_session)],
    user_in: UserCreate,
):
    existing_user = read_user_by_uname(session, user_in.username)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already exists"
        )
    
    # Hash password
    password_hash = hashlib.sha256(user_in.password.encode()).hexdigest()
    
    # Insert user. The auth module can later issue and rotate API keys.
    store_user(
        session=session,
        username=user_in.username,
        password_hash=password_hash,
        api_key=None,
        profile_picture_base64=user_in.profile_picture_base64
    )
    
    return UserResponse(
        username=user_in.username,
        available_coins=DEFAULT_AVAILABLE_COINS,
        reward_coins=DEFAULT_REWARD_COINS,
        profile_picture_base64=user_in.profile_picture_base64
    )


# Endpoint: GET /api/v1.0/users
# Protected endpoint to retrieve own player profile
@router.get("", response_model=UserProfileResponse)
def get_own_profile(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    return UserProfileResponse(
        username=current_user.username,
        available_coins=DEFAULT_AVAILABLE_COINS,
        reward_coins=DEFAULT_REWARD_COINS,
        bet_count=DEFAULT_BET_COUNT,
        counter_bets_spend_coins=DEFAULT_COUNTER_BETS_SPEND_COINS,
        profile_picture_base64=current_user.profile_picture_base64
    )


# Endpoint: GET /api/v1.0/users/{user_id}
# Protected endpoint to retrieve public profile of a user by their ID
@router.get("/{user_id}", response_model=UserPublicResponse)
def get_public_profile(
    session: Annotated[Session, Depends(get_session)],
    user_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
):
    user = read_user_by_id(session, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return UserPublicResponse(
        username=user.username,
        profile_picture_base64=user.profile_picture_base64,
        reward_coins=DEFAULT_REWARD_COINS
    )