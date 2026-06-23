from sqlmodel import Session, select

from db.models.users import User

def read_user_by_uname(session: Session, name: str) -> User | None:
    #Read user from the database by username.
    return session.exec(select(User).where(User.username == name)).first()

def read_user_by_id(session: Session, user_id: int) -> User | None:
    #Read user from the database by user ID.
    return session.get(User, user_id)

def read_user_ids(session: Session) -> list[int]:
    #Read all user IDs from the database.
    statement = select(User.id).where(User.id.is_not(None)).order_by(User.id.asc())
    return list(session.exec(statement).all())

def store_user(
    session: Session,
    username: str,
    password_hash: str,
    api_key: str | None,
    profile_picture_base64: str | None,
) -> User:
    #Store a new user in the database.
    db_user = User(
        username=username,
        password_hash=password_hash,
        api_key=api_key,
        profile_picture_base64=profile_picture_base64
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user
