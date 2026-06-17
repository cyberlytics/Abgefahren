from collections.abc import Iterator
from datetime import datetime, timezone

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mockito import unstub, verify, when

from api.routes import router as api_router
from api.routes import connections as connections_route
from db.base import get_session
from db.models.connection_train_stations import ConnectionTrainStation
from db.models.connections import Connection
from db.models.users import User


API_KEY = "test-api-key"
BASE_PATH = "/api/v1.0/connections"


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


def build_connection(connection_id: int, status: str = "OPEN") -> Connection:
	return Connection(
		id=connection_id,
		vgn_connection_id=f"vgn-{connection_id}",
		origin_name="Nurnberg Hbf",
		destination_name="Erlangen",
		departure_planned_at=datetime(2026, 6, 15, 8, 0, tzinfo=timezone.utc),
		arrival_planned_at=datetime(2026, 6, 15, 8, 30, tzinfo=timezone.utc),
		departure_actual_at=None,
		arrival_actual_at=None,
		line_name="RE 14",
		status=status,
		updated_at=datetime(2026, 6, 15, 7, 45, tzinfo=timezone.utc),
	)


def mock_authenticated_user(session_mock: object) -> None:
	# mock function get_user_by_api_key()
	when(connections_route).get_user_by_api_key(session_mock, API_KEY).thenReturn(
		User(id=1, username="alice", api_key=API_KEY)
	)


def test_get_connections_returns_all_available_connections():
	session_mock = object()
	client = create_client(session_mock)
	first_connection = build_connection(1)
	second_connection = build_connection(2, status="ARRIVED")

	mock_authenticated_user(session_mock)

	# mock function read_connections()
	when(connections_route).read_connections(session_mock).thenReturn(
		[first_connection, second_connection]
	)

	response = client.get(BASE_PATH, headers={"X-API-KEY": API_KEY})

	assert response.status_code == 200
	assert response.json() == [
		{
			"connection_id": 1,
			"origin_name": "Nurnberg Hbf",
			"destination_name": "Erlangen",
			"departure_planned_at": "2026-06-15T08:00:00Z",
			"arrival_planned_at": "2026-06-15T08:30:00Z",
			"departure_actual_at": None,
			"arrival_actual_at": None,
			"line_name": "RE 14",
			"status": "OPEN",
			"updated_at": "2026-06-15T07:45:00Z",
		},
		{
			"connection_id": 2,
			"origin_name": "Nurnberg Hbf",
			"destination_name": "Erlangen",
			"departure_planned_at": "2026-06-15T08:00:00Z",
			"arrival_planned_at": "2026-06-15T08:30:00Z",
			"departure_actual_at": None,
			"arrival_actual_at": None,
			"line_name": "RE 14",
			"status": "ARRIVED",
			"updated_at": "2026-06-15T07:45:00Z",
		},
	]

	verify(connections_route, times=1).get_user_by_api_key(session_mock, API_KEY)
	verify(connections_route, times=1).read_connections(session_mock)


def test_get_betable_connections_returns_only_bettable_connections():
	session_mock = object()
	client = create_client(session_mock)
	bettable_connection = build_connection(3)

	mock_authenticated_user(session_mock)

	# mock function read_bettable_connections()
	when(connections_route).read_bettable_connections(session_mock).thenReturn(
		[bettable_connection]
	)

	response = client.get(f"{BASE_PATH}/betable", headers={"X-API-KEY": API_KEY})

	assert response.status_code == 200
	assert response.json() == [
		{
			"connection_id": 3,
			"origin_name": "Nurnberg Hbf",
			"destination_name": "Erlangen",
			"departure_planned_at": "2026-06-15T08:00:00Z",
			"arrival_planned_at": "2026-06-15T08:30:00Z",
			"departure_actual_at": None,
			"arrival_actual_at": None,
			"line_name": "RE 14",
			"status": "OPEN",
			"updated_at": "2026-06-15T07:45:00Z",
		}
	]

	verify(connections_route, times=1).get_user_by_api_key(session_mock, API_KEY)
	verify(connections_route, times=1).read_bettable_connections(session_mock)


def test_get_connection_returns_existing_connection():
	session_mock = object()
	client = create_client(session_mock)
	connection = build_connection(7)

	mock_authenticated_user(session_mock)

	# mock function read_connection_by_id()
	when(connections_route).read_connection_by_id(session_mock, 7).thenReturn(connection)

	response = client.get(f"{BASE_PATH}/7", headers={"X-API-KEY": API_KEY})

	assert response.status_code == 200
	assert response.json()["connection_id"] == 7
	assert response.json()["status"] == "OPEN"

	verify(connections_route, times=1).get_user_by_api_key(session_mock, API_KEY)
	verify(connections_route, times=1).read_connection_by_id(session_mock, 7)


def test_get_connection_returns_404_for_non_existing_connection():
	session_mock = object()
	client = create_client(session_mock)

	mock_authenticated_user(session_mock)

	# mock function read_connection_by_id()
	when(connections_route).read_connection_by_id(session_mock, 999).thenReturn(None)

	response = client.get(f"{BASE_PATH}/999", headers={"X-API-KEY": API_KEY})

	assert response.status_code == 404
	assert response.json() == {"detail": "Connection not found"}


def test_get_last_train_station_returns_latest_known_stop():
	session_mock = object()
	client = create_client(session_mock)
	connection = build_connection(5)
	train_station = ConnectionTrainStation(
		id=11,
		connection_id=5,
		train_station_name="Furth Hbf",
		arrival_planned_at=datetime(2026, 6, 15, 8, 12, tzinfo=timezone.utc),
		arrival_actual_at=datetime(2026, 6, 15, 8, 14, tzinfo=timezone.utc),
	)

	mock_authenticated_user(session_mock)

	# mock function read_connection_by_id(), read_last_train_station()
	when(connections_route).read_connection_by_id(session_mock, 5).thenReturn(connection)
	when(connections_route).read_last_train_station(session_mock, 5).thenReturn(
		train_station
	)

	response = client.get(
		f"{BASE_PATH}/5/last-train-station",
		headers={"X-API-KEY": API_KEY},
	)

	assert response.status_code == 200
	assert response.json() == {
		"id": 11,
		"connection_id": 5,
		"train_station_name": "Furth Hbf",
		"arrival_planned_at": "2026-06-15T08:12:00Z",
		"arrival_actual_at": "2026-06-15T08:14:00Z",
	}

	verify(connections_route, times=1).get_user_by_api_key(session_mock, API_KEY)
	verify(connections_route, times=1).read_last_train_station(session_mock, 5)


@pytest.mark.parametrize(
    "path",
    [
        BASE_PATH,
        f"{BASE_PATH}/betable",
        f"{BASE_PATH}/7",
        f"{BASE_PATH}/7/last-train-station",
    ],
)
def test_connection_endpoints_return_401_for_invalid_api_key(path: str):
    session_mock = object()
    client = create_client(session_mock)

	# mock function get_user_by_api_key()
    when(connections_route).get_user_by_api_key(session_mock, "invalid-key").thenReturn(
        None
    )

    response = client.get(path, headers={"X-API-KEY": "invalid-key"})

    assert response.status_code == 401
    assert response.json() == {"detail": "API key is missing or invalid"}