from datetime import datetime, timedelta, timezone

from sqlmodel import Session, select

from db.models.bets import Bet
from db.models.connections import Connection
from db.models.users import User


def read_bet_count(session: Session, user_id: int) -> int:
    # Read the number of bets placed by one user.
    statement = select(Bet).where(Bet.user_id == user_id)
    return len(session.exec(statement).all())


def read_total_stake_coins(session: Session, user_id: int) -> int:
    # Read the total stake coins of all bets from one user for the current UTC day.
    now = datetime.now(timezone.utc)
    start_of_day = datetime(now.year, now.month, now.day, tzinfo=timezone.utc)
    start_of_next_day = start_of_day + timedelta(days=1)

    statement = (
        select(Bet)
        .where(Bet.user_id == user_id)
        .where(Bet.placed_at >= start_of_day)
        .where(Bet.placed_at < start_of_next_day)
    )
    return sum(bet.stake_coins for bet in session.exec(statement).all())

def read_connection_status(session: Session, connection_id: int) -> str | None:
    # Read status of connection by connection ID.
    conn = session.get(Connection, connection_id)
    return conn.status if conn else None

def read_bet_by_user_and_connection(session: Session, user_id: int, connection_id: int) -> Bet | None:
    # Read a user's bet on a connection.
    statement = select(Bet).where(Bet.user_id == user_id).where(Bet.connection_id == connection_id)
    return session.exec(statement).first()

def store_bet(session: Session, user: User, connection_id: int, bet_type: str, stake_coins: int) -> Bet:
    # Store a new bet.
    db_bet = Bet(
        user_id=user.id,
        connection_id=connection_id,
        bet_type=bet_type,
        stake_coins=stake_coins
    )
    session.add(db_bet)
    session.commit()
    session.refresh(db_bet)
    return db_bet

def read_bet_by_id(session: Session, bet_id: int) -> Bet | None:
    # Read a bet by its ID.
    return session.get(Bet, bet_id)

def read_open_bets(session: Session, user_id: int) -> list[Bet]:
    # Read all active/open bets of a user.
    statement = (
        select(Bet)
        .join(Connection, Bet.connection_id == Connection.id)
        .where(Bet.user_id == user_id)
        .where(Connection.status.in_(["OPEN", "IN_PROGRESS"]))
    )
    return list(session.exec(statement).all())

def read_completed_bets(session: Session, user_id: int) -> list[dict]:
    # Read all completed bets of a user, returning combined connections data.
    statement = (
        select(Bet, Connection)
        .join(Connection, Bet.connection_id == Connection.id)
        .where(Bet.user_id == user_id)
        .where(Connection.status.in_(["ARRIVED", "CANCELED"]))
    )
    results = session.exec(statement).all()
    
    completed = []
    for bet, conn in results:
        completed.append({
            "id": bet.id,
            "connection_id": bet.connection_id,
            "bet_type": bet.bet_type,
            "stake_coins": bet.stake_coins,
            "placed_at": bet.placed_at,
            "arrival_planned_at": conn.arrival_planned_at,
            "arrival_actual_at": conn.arrival_actual_at,
            "status": conn.status
        })
    return completed
