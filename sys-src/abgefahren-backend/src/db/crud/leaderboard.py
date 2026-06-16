from sqlalchemy import case, func, text, union_all
from sqlmodel import Session, select

from db.models.connections import Connection
from db.models.users import User
from db.models.bets import Bet
# Todo: change following import to actual User model after merge with other endpoint branches. Fixes the issue so that it runs in the backend_#3_API_connections_Endpoint branch.
from db.models.counter_bets import CounterBet


def read_leaderboard(session: Session) -> list[User]:
	# Calculate how late a connection arrived in minutes
	late_minutes = func.timestampdiff(
		text("MINUTE"),
		Connection.arrival_planned_at,
		Connection.arrival_actual_at,
	)
	
	# Check whether a bet wins based on the bet type and delay threshold
	bet_wins = case(
		(Bet.bet_type == "LATE", late_minutes >= 6),
		else_=late_minutes < 6,
	)
	
	# Count winning base bets without a counter bet
	base_bets_without_counter = (
		select(
			Bet.user_id.label("user_id"),
			case((bet_wins, Bet.stake_coins * 2), else_=0).label("amount"),
		)
		.select_from(Bet)
		.join(Connection, Connection.id == Bet.connection_id)
		.outerjoin(CounterBet, CounterBet.base_bet_id == Bet.id)
		.where(Connection.arrival_actual_at.is_not(None))
		.where(CounterBet.id.is_(None))
	)
	
	# Count winning base bets that have a counter bet attached
	base_bets_with_counter = select(
		Bet.user_id.label("user_id"),
		case(
			(bet_wins, (Bet.stake_coins + CounterBet.stake_coins) * 2),
			else_=0,
		).label("amount"),
	).select_from(Bet).join(Connection, Connection.id == Bet.connection_id).join(
		CounterBet, CounterBet.base_bet_id == Bet.id
	).where(Connection.arrival_actual_at.is_not(None))
	
	# Count winning counter bets for the opposing user
	counter_bets_with_counter = select(
		CounterBet.user_id.label("user_id"),
		case(
			(bet_wins, 0),
			else_=(Bet.stake_coins + CounterBet.stake_coins) * 2,
		).label("amount"),
	).select_from(Bet).join(Connection, Connection.id == Bet.connection_id).join(
		CounterBet, CounterBet.base_bet_id == Bet.id
	).where(Connection.arrival_actual_at.is_not(None))
	
	# Combine all coin contributions into one grouped scoreboard
	won_coins = union_all(
		base_bets_without_counter,
		base_bets_with_counter,
		counter_bets_with_counter,
	).subquery()
	
	# Sum all coins per user for the final ranking
	scoreboard = (
		select(
			won_coins.c.user_id.label("user_id"),
			func.sum(won_coins.c.amount).label("won_coins"),
		)
		.group_by(won_coins.c.user_id)
		.subquery()
	)
	
	# Return users ordered by earned coins and stable by user id
	statement = (
		select(User)
		.outerjoin(scoreboard, scoreboard.c.user_id == User.id)
		.order_by(func.coalesce(scoreboard.c.won_coins, 0).desc(), User.id.asc())
	)
	return list(session.exec(statement).all())