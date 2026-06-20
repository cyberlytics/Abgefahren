import pytest
import hashlib

from collections.abc import Iterator
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mockito import ANY, when, unstub
from sqlmodel import Session

from api.routes.auth import router as auth_router
from api.routes import router as api_router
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
    app.include_router(api_router)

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
    when(auth_route).set_api_key(session_mock, user, ANY).thenReturn(None)

    response = client.post(BASE_URL_LOGIN, json={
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

    assert response.status_code == 422

def test_login_nonexistent_user() -> None:
    # Test login with valid credentials
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).read_user_by_uname(session_mock, "testuser").thenReturn(user)

    response = client.post(BASE_URL_LOGIN, data={
        "password": PASSWORD
        })

    assert response.status_code == 422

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

    assert response.status_code == 422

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

    assert response.status_code == 422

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

    assert response.status_code == 422



### Test the /api/v1.0/auth/logout endpoint ###

def test_logout_valid_key() -> None:
    # Test login with valid credentials
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).get_user_by_api_key(session_mock, API_KEY).thenReturn(user)
    when(auth_route).set_api_key(session_mock, user, None).thenReturn(None)

    response = client.post(BASE_URL_LOGOUT, headers={
        "X-API-KEY": API_KEY
        })

    assert response.status_code == 200


def test_logout_invalid_key() -> None:
    # Test login with valid credentials
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).get_user_by_api_key(session_mock, "invalid-key").thenReturn(None)

    response = client.post(BASE_URL_LOGOUT, data={
        "X-API-KEY": "invalid-key"
        })

    assert response.status_code == 401

def test_logout_no_key() -> None:
    # Test logout without token
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).get_user_by_api_key(session_mock, ANY).thenReturn(None)

    response = client.post(BASE_URL_LOGOUT, data={

    })

    assert response.status_code == 401

def test_logout_empty_key() -> None:
    # Test logout without token
    session_mock = object()
    client = create_client(session_mock)
    user = build_user()

    when(auth_route).get_user_by_api_key(session_mock, ANY).thenReturn(None)

    response = client.post(BASE_URL_LOGOUT, data={
        "X-API-KEY": ""
    })

    assert response.status_code == 401



