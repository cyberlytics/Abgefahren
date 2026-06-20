from fastapi import APIRouter, Depends, HTTPException, Header, status
from typing import Annotated
from sqlmodel import Session


from api.schemas.counter_bets import (
    CounterBetCreate,
    CounterBetResponse,
    BetableBaseResponse,
    CompletedCounterBetResponse,
)
from db.base import get_session
from db.crud.counter_bets import (
    read_counter_bet_by_user_and_base,
    get_betable_base_bets,
    read_open_counter_bets,
    read_completed_counter_bets,
    store_counter_bet,
)
from db.models.bets import Bet
from db.models.connections import Connection
from api.routes.users import get_current_user
from db.models.users import User
from db.crud.bets import read_bet_by_id
from db.crud.connections import read_connection_by_id

router = APIRouter(prefix="/counter-bets", tags=["counter-bets"])

@router.post("", response_model=CounterBetResponse, status_code=status.HTTP_201_CREATED)
def place_counter_bet(
    data: CounterBetCreate,
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[Session, Depends(get_current_user)]
):
    # Base bet exist?
    base_bet = read_bet_by_id(session, data.base_bet_id)
    if not base_bet:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Base Bet not found!")
    
    # Connection still open?
    connection = read_connection_by_id(session, base_bet.connection_id)
    if not connection or connection.status != "OPEN":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Counter bet can not be longer placed")
    
    # Check for not counter betting on own bet
    if base_bet.user_id == current_user.id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Counter bet is currently not allowed")

    # Already existing counter bet on this bet
    existing = read_counter_bet_by_user_and_base(session, current_user.id, data.base_bet_id)
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Counter bet already exists")

    # Stake not over 20
    if data.stake_coins > 20:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Maximum stake is 20 coins")
    
    return store_counter_bet(session, current_user.id, data.base_bet_id, data.stake_coins)

@router.get("/betable", response_model=list[BetableBaseResponse])
def get_betable(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    return get_betable_base_bets(session, current_user.id)

@router.get("/open", response_model=list[CounterBetResponse])
def get_open(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    return read_open_counter_bets(session, current_user.id)

@router.get("/completed", response_model=list[CompletedCounterBetResponse])
def get_completed_counter_bets(
    session: Annotated[Session, Depends(get_session)],
    current_user: Annotated[User, Depends(get_current_user)],
):
    db_counter_bets = read_completed_counter_bets(session, current_user.id)
    completed = []

    for cb in db_counter_bets:
        outcome = "LATE"
        if cb["status"] == "ARRIVED":
            planned = cb["arrival_planned_at"]
            actual = cb["arrival_actual_at"]
            if actual and planned:
                diff_seconds = (actual - planned).total_seconds()
                if diff_seconds < 360:
                    outcome = "ON_TIME"

        # Base bet wins, if bet_type = outcome
        base_bet_won = (cb["bet_type"] == outcome)

        # Counter Bets wins, if base bet loose
        result = "LOST" if base_bet_won else "WON"

        completed.append({
            "id": cb["id"],
            "base_bet_id": cb["base_bet_id"],
            "stake_coins": cb["stake_coins"],
            "result": result,
            "placed_at": cb["placed_at"],
        })

    return completed