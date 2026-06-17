from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlmodel import Session, select

from api.schemas.bets import BetCreate, BetResponse, BetDetailResponse, CompletedBetResponse
from db.base import get_session
from db.crud.bets import (
    read_connection_status,
    read_bet_by_user_and_connection,
    store_bet,
    read_bet_by_id,
    read_open_bets,
    read_completed_bets,
    read_total_stake_coins,
)
from db.models.users import User

router = APIRouter(prefix="/bets", tags=["bets"])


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


# Endpoint: POST /api/v1.0/bets
# Protected endpoint to place a new bet on a connection
@router.post("", response_model=BetResponse, status_code=status.HTTP_201_CREATED)
def create_bet(
    session: Annotated[Session, Depends(get_session)],
    bet_in: BetCreate,
    current_user: Annotated[User, Depends(get_current_user)],
):
    user_id = current_user.id
    
    # Validate stake coins
    if bet_in.stake_coins not in [1, 5, 10, 20]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid bet parameters: stake_coins must be 1, 5, 10, or 20"
        )
        
    # Validate bet type
    if bet_in.bet_type not in ["ON_TIME", "LATE"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid bet parameters: bet_type must be ON_TIME or LATE"
        )

    # 1. Check if connection exists and is OPEN
    conn_status = read_connection_status(session, bet_in.connection_id)
    if not conn_status:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Connection not found"
        )
    if conn_status != "OPEN":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Connection is no longer open"
        )
        
    # 2. Check if user already placed a bet on this connection
    existing_bet = read_bet_by_user_and_connection(session, user_id, bet_in.connection_id)
    if existing_bet:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A bet from the player already exists for this connection"
        )

    available_coins = 50 - read_total_stake_coins(session, user_id)
    if available_coins < bet_in.stake_coins:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Not enough available coins"
        )
        
    # 3. Insert the bet
    created_bet = store_bet(
        session=session,
        user=current_user,
        connection_id=bet_in.connection_id,
        bet_type=bet_in.bet_type,
        stake_coins=bet_in.stake_coins
    )
            
    return created_bet


# Endpoint: GET /api/v1.0/bets/open
# Protected endpoint to retrieve all active/open bets of the current player
@router.get("/open", response_model=list[BetResponse])
def get_open_bets(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    open_bets = read_open_bets(session, current_user.id)
    return open_bets


# Endpoint: GET /api/v1.0/bets/completed
# Protected endpoint to retrieve all completed and evaluated bets of the current player
@router.get("/completed", response_model=list[CompletedBetResponse])
def get_completed_bets(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    db_bets = read_completed_bets(session, current_user.id)
            
    completed_bets = []
    for bet in db_bets:
        outcome = "LATE"
        if bet["status"] == "ARRIVED":
            planned = bet["arrival_planned_at"]
            actual = bet["arrival_actual_at"]
            if actual and planned:
                diff_seconds = (actual - planned).total_seconds()
                if diff_seconds < 360:
                    outcome = "ON_TIME"
        
        result = "WON" if bet["bet_type"] == outcome else "LOST"
        completed_bets.append({
            "id": bet["id"],
            "connection_id": bet["connection_id"],
            "bet_type": bet["bet_type"],
            "stake_coins": bet["stake_coins"],
            "result": result,
            "placed_at": bet["placed_at"]
        })
        
    return completed_bets


# Endpoint: GET /api/v1.0/bets/{base_bet_id}
# Protected endpoint to retrieve details of a specific bet by its ID
@router.get("/{base_bet_id}", response_model=BetDetailResponse)
def get_bet_by_id(
    session: Annotated[Session, Depends(get_session)],
    base_bet_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
):
    bet = read_bet_by_id(session, base_bet_id)
    if not bet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bet not found"
        )
    return bet