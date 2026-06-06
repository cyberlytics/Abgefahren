from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session


router = APIRouter(prefix="/auth", tags=["auth"])

# TODO: Define login endpoint.
@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = 
    if not user or not verify_password(request.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Benutzername oder Passwort falsch")
    # api_key = 
    # api key noch setzen, fehlt noch
    return {"api_key": api_key}

# TODO: Define logout endpoint.
@router.post("/logout", status_code=200)
def logout(db: Session = DEpends(get_db), x_api_key: str = Header(...)):
    user = 
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Ungültiger oder fehlender API-Schlüssel")
    
    # Code für api key fehlt
    return {"message": "Erfolgreich ausgeloggt"}