import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mockito import when
from main import app 
from db.crud.auth import get_user_by_api_key



@pytest.fixture(scope="module")
def client():
    with TestClient(app) as client:
        yield client


# Test the /api/v1.0/auth/login endpoint

def test_login_valid_credentials(client):
    # Test login with valid credentials
    login_data = {"username": "testuser", "password": "testpass"}
    response = client.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 200
    data = response.json()
    assert "api_key" in data
    assert data["token_type"] == "bearer"

def test_login_wrong_password(client):
    # Test login with wrong passwrod
    login_data = {"username": "testuser", "password": "wrongpass"}
    response = client.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Invalid password"}

def test_login_nonexistent_user(client):
    # Test login with non-existent user
    login_data = {"username": "nonexistent", "password": "testpass"}
    response = client.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Invalid username or password"}

def test_login_empty_password(client):
    # Test login with empty password
    login_data = {"username": "testuser", "password": ""}
    response = client.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Empty password"}

def test_login_empty_username(client):
    # Test login with empty username
    login_data = {"username": "", "password": "testpass"}
    response = client.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Empty username"}

def test_login_empty_credentials(client):
    # Test login with empty credentials
    login_data = {}
    response = client.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Empty username"}



def test_get_valid_api_key(client):
    # Mock the get_user_by_api_key function
    login_data = {"username": "testuser", "password": "testpass"}
    response = client.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 200
    data = response.json()
    api_key = data["api_key"]
    when(get_user_by_api_key).called_with(api_key).thenReturn({"username": "testuser"})

def test_get_invalid_api_key(client):
    # Mock the get_user_by_api_key function for an invalid API key
    login_data = {"username": "testuser", "password": "testpass"}
    response = client.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 200
    data = response.json()
    api_key = data["api_key"]
    when(get_user_by_api_key).called_with(api_key).thenReturn(None)



# Test the /api/v1.0/auth/logout endpoint

def test_logout_valid_key(client):
    # Test logout with valid token
    login_data = {"username": "testuser", "password": "testpass"}
    response = client.post("/api/v1.0/auth/login", data=login_data)

    assert response.status_code == 200
    data = response.json()
    api_key = data["api_key"]

    response = client.post("/api/v1.0/auth/logout", headers={"X-API-KEY": api_key})
    assert response.status_code == 200
    data = response.json()
    assert data == {"detail": "Successfully logged out"}

def test_logout_invalid_key(client):
    # Test logout with invalid token
    response = client.post("/api/v1.0/auth/logout", headers={"X-API-KEY": "invalidapikey"})

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Invalid API key"}

def test_logout_no_key(client):
    # Test logout without token
    response = client.post("/api/v1.0/auth/logout")

    assert response.status_code == 401
    data = response.json()
    assert data == {"detail": "Not authenticated"}

def test_logout_empty_key(client):
    # Test logout with empty token
    response = client.post("/api/v1.0/auth/logout", headers={"X-API-KEY"})

    assert response.status_code == 401
    data = response.json() 
    assert data == {"detail": "No token"}

