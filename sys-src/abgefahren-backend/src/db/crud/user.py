from sqlmodel import Session
from src.db.models.users import User

def set_api_key(db: Session, user: User, api_key: str | None):
    user.api_key = api_key
    db.commit()
    db.refresh(user)