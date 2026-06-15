from sqlmodel import Session, select

from db.models.counter_bets import CounterBet
from db.models.bets import Bet
from db.models.connections import Connection

def store_counter_bet(
        session: Session, user_id: int, base_bet_id: int, stake_coins: int
) -> CounterBet:
    db_counter_bet = CounterBet(
        user_id=user_id,
        base_bet_id=base_bet_id,
        stake_coins=stake_coins
    )
    session.add(db_counter_bet)
    session.commit()
    session.refresh(db_counter_bet)
    return db_counter_bet

def read_counter_bet_by_user_and_base(
    session: Session, 
    user_id: int, 
    base_bet_id: int
) -> CounterBet | None:
    return session.exec(
        select(CounterBet).where(
            CounterBet.user_id == user_id,
            CounterBet.base_bet_id == base_bet_id
        )
    )

def get_betable_base_bets(
        session: Session, user_id: int
) -> list:
    """BaseBets on which the user don't has an actuall CounterBet and where the Connection ist OPEN."""
    statement = (
        select(Bet, Connection)
        .join(Connection, Bet.connection_id == Connection.id)
        .where(Connection.status == "OPEN",
               Bet.user_id != user_id
        )
    )
    results = session.exec(statement).all()

    own_counter_bets = session.exec(
        select(CounterBet).where(CounterBet.user_id == user_id)
    ).all()
    already_bet_ids = {CounterBet.base_bet_id for cb in own_counter_bets}

    return[
        {
            "base_bet_id": Bet.id,
            "user_id": Bet.user_id,
            "connection_id": Bet.connection_id,
            "stake_coins": Bet.stake_coins
        }
        for bet, connection in results
        if Bet.id not in already_bet_ids
    ]

def read_open_counter_bets(
        session: Session,
        user_id: int
) -> list[CounterBet]:
    statement = (
        select(CounterBet)
        .join(Bet, CounterBet.base_bet_id == Bet.id)
        .join(Connection, Bet.connection_id == Connection.id)
        .where(
            CounterBet.user_id == user_id,
            Connection.status == "OPEN",
        )
    )
    return session.exec(statement).all()


def read_completed_counter_bets(session: Session, user_id: int) -> list[dict]:
    """Read all completed counter bets of a user, returning combined connection data."""
    statement = (
        select(CounterBet, Bet, Connection)
        .join(Bet, CounterBet.base_bet_id == Bet.id)
        .join(Connection, Bet.connection_id == Connection.id)
        .where(CounterBet.user_id == user_id)
        .where(Connection.status.in_(["ARRIVED", "CANCELED"]))
    )
    results = session.exec(statement).all()

    completed = []
    for counter_bet, bet, conn in results:
        completed.append({
            "id": counter_bet.id,
            "base_bet_id": counter_bet.base_bet_id,
            "stake_coins": counter_bet.stake_coins,
            "placed_at": counter_bet.placed_at,
            "bet_type": bet.bet_type,
            "arrival_planned_at": conn.arrival_planned_at,
            "arrival_actual_at": conn.arrival_actual_at,
            "status": conn.status,
        })
    return completed