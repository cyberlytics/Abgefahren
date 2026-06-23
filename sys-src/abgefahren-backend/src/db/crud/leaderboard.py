from sqlmodel import Session

from db.crud.users import read_user_by_id, read_user_ids
from db.models.users import User


def read_leaderboard(session: Session) -> list[User]:
	from api.routes.users import get_reward_coins

	leaderboard_entries: list[tuple[User, int, int]] = []

	for user_id in read_user_ids(session):
		user = read_user_by_id(session, user_id)
		if user is None or user.id is None:
			continue

		reward_coins = get_reward_coins(session, user.id)
		leaderboard_entries.append((user, reward_coins, user.id))

	# -entry[1] sorts reward_coins in descending order
	leaderboard_entries.sort(key=lambda entry: (-entry[1], entry[2]))
	return [user for user, _, _ in leaderboard_entries]
