import pytest
import hashlib

from collections.abc import Iterator
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mockito import ANY, when, unstub
from sqlmodel import Session

from api.routes.auth import router as auth_router
from db.base import get_session
from db.models.users import User
import api.routes.auth as auth_route

BASE_URL_LOGIN = "/api/v1.0/auth/login"
BASE_URL_LOGOUT = "/api/v1.0/auth/logout"

API_KEY = "valid-api-key-abc123"
PASSWORD = "passwort123"
PASSWORD_HASH = hashlib.sha256(PASSWORD.encode()).hexdigest()

@pytest.fixture(autouse=True)
def cleanup_mocks() -> Iterator[None]:
    yield
    # unstub() removes all mockito mocks so the next test runs clean
    unstub()

def create_client(session_mock: object) -> TestClient:
    app = FastAPI()
    app.include_router(auth_router)

    def override_get_session() -> Iterator[object]:
        yield session_mock

    app.dependency_overrides[get_session] = override_get_session
    return TestClient(app)

def build_user() -> User:
    return User(
        id=1,
        username="testuser",
        api_key=API_KEY,
        password_hash=PASSWORD_HASH
    )


### Test the /api/v1.0/auth/login endpoint ###

def test_login_valid_credentials() -> None:
    # Test login with valid credentials
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).read_user_by_uname(session_mock, "testuser").thenReturn(user)
    when(auth_route).set_api_key(session_mock, user, ANY).thenReturn(api_key=API_KEY)

    response = client.post(BASE_URL_LOGIN, data={
        "username": "testuser",
        "password": PASSWORD
        })

    assert response.status_code == 200
    assert "api_key" in response.json()

def test_login_wrong_password() -> None:
    # Test login with valid credentials
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).read_user_by_uname(session_mock, "testuser").thenReturn(user)

    response = client.post(BASE_URL_LOGIN, data={
        "username": "testuser"
        })

    assert response.status_code == 404

def test_login_nonexistent_user() -> None:
    # Test login with valid credentials
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).read_user_by_uname(session_mock, "testuser").thenReturn(user)

    response = client.post(BASE_URL_LOGIN, data={
        "password": PASSWORD
        })

    assert response.status_code == 404

def test_login_empty_password() -> None:
    # Test login with valid credentials
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).read_user_by_uname(session_mock, "testuser").thenReturn(user)

    response = client.post(BASE_URL_LOGIN, data={
        "username": "testuser",
        "password": ""
        })

    assert response.status_code == 404

def test_login_empty_username() -> None:
    # Test login with valid credentials
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).read_user_by_uname(session_mock, "testuser").thenReturn(user)

    response = client.post(BASE_URL_LOGIN, data={
        "username": "",
        "password": PASSWORD
        })

    assert response.status_code == 404

def test_login_empty_credentials() -> None:
    # Test login with valid credentials
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).read_user_by_uname(session_mock, "testuser").thenReturn(user)

    response = client.post(BASE_URL_LOGIN, data={
        "username": "",
        "password": ""
        })

    assert response.status_code == 404



### Test the /api/v1.0/auth/logout endpoint ###

def test_logout_valid_key(client):
    # Test logout with valid token
    login_data = {"username": "testuser", "password": "testpass"}
    response = client.post(BASE_URL_LOGIN, data=login_data)

    assert response.status_code == 200
    data = response.json()
    api_key = data["api_key"]

    response = client.post(BASE_URL_LOGOUT, headers={"X-API-KEY": api_key})
    assert response.status_code == 200
    data = response.json()
    assert data == {"detail": "Successfully logged out"}

def test_logout_invalid_key(client):
    # Test logout with invalid token
    response = client.post(BASE_URL_LOGOUT, headers={"X-API-KEY": "invalidapikey"})

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Invalid API key"}

def test_logout_no_key(client):
    # Test logout without token
    response = client.post(BASE_URL_LOGOUT)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Not authenticated"}

def test_logout_empty_key(client):
    # Test logout with empty token
    response = client.post(BASE_URL_LOGOUT, headers={"X-API-KEY": ""})

    assert response.status_code == 401
    data = response.json() 
    assert data == {"detail": "No token"}

