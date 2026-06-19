import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mockito import unstub, when
from main import app 
from db.crud.auth import get_user_by_api_key



@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c

def test_login_valid_credentials(c):
    # Test login with valid credentials
    login_data = {"username": "testuser", "password": "testpass"}
    response = c.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_wrong_password(c):
    # Test login with wrong passwrod
    login_data = {"username": "testuser", "password": "wrongpass"}
    response = c.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Invalid password"}

def test_login_nonexistent_user(c):
    # Test login with non-existent user
    login_data = {"username": "nonexistent", "password": "testpass"}
    response = c.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Invalid username or password"}

def test_login_empty_password(c):
    # Test login with empty password
    login_data = {"username": "testuser", "password": ""}
    response = c.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Empty password"}

def test_login_empty_username(c):
    # Test login with empty username
    login_data = {"username": "", "password": "testpass"}
    response = c.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Empty username"}

def test_login_empty_credentials(c):
    # Test login with empty credentials
    login_data = {}
    response = c.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Empty username"}

def test_get_valid_api_key(c):
    # Mock the get_user_by_api_key function
    login_data = {"username": "testuser", "password": "testpass"}
    response = c.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 200
    data = response.json()
    api_key = data["access_token"]
    when(get_user_by_api_key).called_with(api_key).thenReturn({"username": "testuser"})

def test_get_invalid_api_key(c):
    # Mock the get_user_by_api_key function for an invalid API key
    login_data = {"username": "testuser", "password": "testpass"}
    response = c.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 200
    data = response.json()
    api_key = data["access_token"]
    when(get_user_by_api_key).called_with(api_key).thenReturn(None)

