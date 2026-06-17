from collections.abc import Iterator

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mockito import unstub, verify, when

from api.routes import router as api_router
from api.routes import leaderboard as leaderboard_route
from db.base import get_session
from db.models.users import User


API_KEY = "test-api-key"
BASE_PATH = "/api/v1.0/leaderboard"


@pytest.fixture(autouse=True)
def cleanup_mocks() -> Iterator[None]:
	yield
	# unstub() removes all mockito mocks so the next test runs clean
	unstub()


# helper creates mocking object for database
def create_client(session_mock: object) -> TestClient:
	app = FastAPI()
	app.include_router(api_router)

	def override_get_session() -> Iterator[object]:
		yield session_mock

	app.dependency_overrides[get_session] = override_get_session
	return TestClient(app)


def build_user(user_id: int, username: str) -> User:
	return User(id=user_id, username=username, api_key=f"key-{user_id}")


def mock_authenticated_user(session_mock: object) -> None:
	# mock function get_user_by_api_key()
	when(leaderboard_route).get_user_by_api_key(session_mock, API_KEY).thenReturn(
		build_user(1, "alice")
	)


def test_get_leaderboard_returns_ranked_users():
	session_mock = object()
	client = create_client(session_mock)
	leaderboard_users = [build_user(10, "alice"), build_user(12, "bob")]

	mock_authenticated_user(session_mock)

	# mock function read_leaderboard()
	when(leaderboard_route).read_leaderboard(session_mock).thenReturn(leaderboard_users)

	response = client.get(BASE_PATH, headers={"X-API-KEY": API_KEY})

	assert response.status_code == 200
	assert response.json() == [
		{"rank": 1, "user_id": 10},
		{"rank": 2, "user_id": 12},
	]
	verify(leaderboard_route, times=1).read_leaderboard(session_mock)

def test_get_leaderboard_handles_empty_leaderboard():
	session_mock = object()
	client = create_client(session_mock)
	mock_authenticated_user(session_mock)

	# mock function read_leaderboard()
	when(leaderboard_route).read_leaderboard(session_mock).thenReturn([])

	response = client.get(BASE_PATH, headers={"X-API-KEY": API_KEY})

	assert response.status_code == 200
	assert response.json() == []


def test_leaderboard_endpoint_return_401_for_invalid_api_key():
    session_mock = object()
    client = create_client(session_mock)

	# mock function get_user_by_api_key()
    when(leaderboard_route).get_user_by_api_key(session_mock, "invalid-key").thenReturn(
        None
    )

    response = client.get(BASE_PATH, headers={"X-API-KEY": "invalid-key"})

    assert response.status_code == 401
    assert response.json() == {"detail": "API key is missing or invalid"}