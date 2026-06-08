import hashlib
import secrets
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Header, status
from sqlmodel import Session, select

from api.schemas.auth import LoginRequest, LoginResponse
from db.base import get_session
from db.models.users import User


router = APIRouter(prefix="/auth", tags=["auth"])   #Complete URL: /api/v1.0/auth/login


# TODO: Define login endpoint.
@router.post("/login", response_model=LoginResponse)
def login(
    data: LoginRequest,
    session: Annotated[Session, Depends(get_session)],  #Depends(get_session) will provide a database session to the endpoint function
):
    password_hash = hashlib.sha256(data.password.encode()).hexdigest()

    user = session.exec(select(User).where
                        (User.username == data.username,
                        User.password_hash == password_hash)
                        ).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid attributes or request parameters")
    
    api_key = secrets.token_hex(32) # Generate a random API key
    session.add(user)   # Add the user to the session to track changes
    session.commit()    # Commit the update to the database
    session.refresh(user)   # Refresh the user instance to get the updated API key from the database

    return LoginResponse(api_key=user.api_key)



# TODO: Define logout endpoint.
@router.post("/logout", status_code=status.HTTP_200_OK)
def logout(
    session: Annotated[Session, Depends(get_session)],
    x_api_key: str | None = Header(None, alias="X-API-Key")
):
    # Check if the API key is provided in the request header, or already NULL because of Logout
    if not x_api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="API key is missing or invalid"
        )

    user = session.exec(select(User).where(User.api_key == x_api_key)).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="API key is missing or invalid")
    
    user.api_key = None
    session.add(user)
    session.commit()