from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    __tablename__ = "users"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True, nullable=False)
    profile_picture_base64: Optional[str] = Field(default=None, nullable=True)
    api_key: Optional[str] = Field(default=None, unique=True, index=True, nullable=True)
    password_hash: Optional[str] = Field(default=None, nullable=True)
