from sqlmodel import Session, select

from db.models.users import User


def set_api_key(session: Session, user: User, api_key: str | None) -> None:
    user.api_key = api_key
    session.add(user) # Add the user to the session to track changes
    session.commit() # Commit the update to the database
    session.refresh(user) # Refresh the user instance to get the updated API key from the database


def get_user_by_api_key(session: Session, api_key: str) -> User | None:
    return session.exec(select(User).where(User.api_key == api_key)).first()
