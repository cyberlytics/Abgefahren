from collections.abc import Iterator
from datetime import datetime, timezone

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mockito import unstub, when, ANY

from api.routes import router as api_router
from api.routes import counter_bets as counter_bets_route
from api.routes import connections as connections_route
from api.routes.users import get_current_user
from db.base import get_session
from db.models.connections import Connection
from db.models.users import User
from db.models.bets import Bet
from db.models.counter_bets import CounterBet
from db.crud.auth import get_user_by_api_key
import db.crud.bets as bets_crud
import db.crud.connections as connections_crud
import db.crud.auth as auth_crud
import api.routes.auth as auth_route

API_KEY = "valid-api-key-abc123"
BASE_URL = "/api/v1.0/counter-bets"


@pytest.fixture(autouse=True)
def cleanup_mocks() -> Iterator[None]:
    yield
    # unstub() removes all mockito mocks so the next test runs clean
    unstub()


# helper creates mocking object for database
def create_client(session_mock: object) -> TestClient:
    # Mock client for unauthorized tests, needed if there is no header given
    app = FastAPI()
    app.include_router(api_router)

    def override_get_session() -> Iterator[object]:
        yield session_mock

    app.dependency_overrides[get_session] = override_get_session
    return TestClient(app)

def create_authenticated_client(session_mock: object, current_user : User = None) -> TestClient:
    # mock client for authorized tests, for all protected endpoints, needed if there is a header given
    app = FastAPI()
    app.include_router(api_router)

    def override_get_session() -> Iterator[object]:
        yield session_mock

    def override_get_user() -> Iterator[object]:
        yield current_user or User(id=1, username="testuser", api_key=API_KEY)

    app.dependency_overrides[get_session] = override_get_session
    app.dependency_overrides[get_current_user] =override_get_user
    return TestClient(app)

def build_user() -> User:
    return User(id=1, username="testuser", api_key=API_KEY)

def build_base_bet(user_id: int = 2) -> Bet:
    return Bet(
        id=50,
        user_id=user_id,
        connection_id=5,
        bet_type="ON_TIME",
        stake_coins=20,
        placed_at=datetime(2026, 4, 28, 16, 0, tzinfo=timezone.utc),
    )

def build_counter_bet(connection_id: int, status: str = "OPEN") -> CounterBet:
    return CounterBet(
        id=200,
        base_bet_id=50,
        user_id=1,
        stake_coins=20,
        placed_at=datetime(2026, 4, 28, 16, 10, tzinfo=timezone.utc),
    )

def build_connection(connection_id: int, status: str = "OPEN") -> Connection:
	return Connection(
		id=connection_id,
		vgn_connection_id=f"vgn-{connection_id}",
		origin_name="Nurnberg Hbf",
		destination_name="Erlangen",
        departure_planned_at=datetime(2026, 4, 28, 8, 0, tzinfo=timezone.utc),
        arrival_planned_at=datetime(2026, 4, 28, 8, 30, tzinfo=timezone.utc),
		departure_actual_at=None,
		arrival_actual_at=None,
		line_name="RE 14",
		status=status,
        updated_at=datetime(2026, 4, 28, 7, 45, tzinfo=timezone.utc),
	)

'''
def mock_authenticated_user(session_mock: object) -> None:
    when(counter_bets_route).get_user_by_api_key(session_mock, API_KEY).thenReturn(
		User(id=1, username="testuser", api_key=API_KEY)
	)
'''

### Test the /api/v1.0/counter-bets endpoint ###

def test_place_counter_bet_success() -> None:
    session_mock = object()
    client = create_authenticated_client(session_mock)
    #mock_authenticated_user(session_mock)
    
    when(counter_bets_route).read_bet_by_id(session_mock, 50).thenReturn(build_base_bet())
    when(counter_bets_route).read_connection_by_id(session_mock, 5).thenReturn(build_connection(connection_id=5))
    when(counter_bets_route).read_counter_bet_by_user_and_base(session_mock, 1, 50).thenReturn(None)
    when(counter_bets_route).store_counter_bet(session_mock, 1, 50, 20).thenReturn(build_counter_bet(connection_id=6))
        
    response = client.post(BASE_URL, json={
        "base_bet_id": 50,
        "stake_coins": 20,
    }, headers={"X-API-KEY": API_KEY})

    assert response.status_code == 201
    assert response.json()["base_bet_id"] == 50

def test_place_counter_bet_unauthorized() -> None:
    session_mock = object()
    client = create_client(session_mock)

    response = client.post(BASE_URL, json={
        "base_bet_id": 50,
        "stake_coins": 20,
    })

    assert response.status_code == 401

def test_place_counter_bet_base_bet_not_found() -> None:
    session_mock = object()
    client = create_authenticated_client(session_mock)
    
    when(counter_bets_route).read_bet_by_id(session_mock, 999).thenReturn(build_base_bet())

    response = client.post(BASE_URL, json={
        "base_bet_id": 999,
        "stake_coins": 20,
    }, headers={"X-API-KEY": API_KEY})

    assert response.status_code == 404

def test_place_counter_bet_connection_closed() -> None:
    session_mock = object()
    client = create_authenticated_client(session_mock)

    when(counter_bets_route).read_bet_by_id(session_mock, 50).thenReturn(build_base_bet())
    when(counter_bets_route).read_connection_by_id(session_mock, 5).thenReturn(build_connection(connection_id=5, status="ARRIVED"))

    response = client.post(BASE_URL, json={
        "base_bet_id": 50,
        "stake_coins": 20,
    }, headers={"X-API-KEY": API_KEY})

    assert response.status_code == 409

def test_place_counter_bet_already_exist() -> None:
    session_mock = object()
    client = create_authenticated_client(session_mock)

    when(counter_bets_route).read_bet_by_id(session_mock, 50).thenReturn(build_base_bet())
    when(counter_bets_route).read_connection_by_id(session_mock, 5).thenReturn(build_connection(connection_id=5))
    when(counter_bets_route).read_counter_bet_by_user_and_base(session_mock, 1, 50).thenReturn(build_counter_bet(connection_id=200)) # 200 because the initial value is also 200

    response = client.post(BASE_URL, json={
        "base_bet_id": 50,
        "stake_coins": 20,
    }, headers={"X-API-KEY": API_KEY})

    assert response.status_code == 409

def test_place_counter_bet_stake_too_high() -> None:
    session_mock = object()
    client = create_authenticated_client(session_mock)

    when(counter_bets_route).read_bet_by_id(session_mock, 50).thenReturn(build_base_bet())
    when(counter_bets_route).read_connection_by_id(session_mock, 5).thenReturn(build_connection(connection_id=5))
    when(counter_bets_route).read_counter_bet_by_user_and_base(session_mock, 1, 50).thenReturn(None)
    when(counter_bets_route).store_counter_bet(session_mock, 1, 50, 25).thenReturn(build_counter_bet(connection_id=6))

    response = client.post(BASE_URL, json={
        "base_bet_id": 50,
        "stake_coins": 25,
    }, headers={"X-API-KEY": API_KEY})

    assert response.status_code == 409


### Test the /api/v1.0/counter-bets/betable endpoint ###

def test_get_betable_success() -> None:
    session_mock = object()
    client = create_authenticated_client(session_mock)

    when(counter_bets_route).get_betable_base_bets(session_mock, 1).thenReturn([{
        "base_bet_id": 50,
        "user_id": 2,
        "connection_id": 5,
        "stake_coins": 10,
    }])
    response = client.get(f"{BASE_URL}/betable", headers={"X-API-KEY": API_KEY})

    assert response.status_code == 200

def test_get_betable_unauthorized() -> None:
    session_mock = object()
    client = create_client(session_mock)

    response = client.get(f"{BASE_URL}/betable")

    assert response.status_code == 401


### Test the /api/v1.0/counter-bets/open endpoint ###

def test_get_open_success() -> None:
    session_mock = object()
    client = create_authenticated_client(session_mock)

    when(counter_bets_route).read_bet_by_id(session_mock, 50).thenReturn(build_base_bet())
    when(counter_bets_route).read_connection_by_id(session_mock, 5).thenReturn(build_connection(connection_id=5))
    when(counter_bets_route).read_counter_bet_by_user_and_base(session_mock, 1, 50).thenReturn(None)
    when(counter_bets_route).store_counter_bet(session_mock, 1, 50, 25).thenReturn(build_counter_bet(connection_id=6))

    response = client.get(f"{BASE_URL}/open", headers={"X-API-KEY": API_KEY})

    assert response.status_code == 200

def test_get_open_unauthorized() -> None:
    session_mock = object()
    client =create_client(session_mock)

    response = client.get(f"{BASE_URL}/open")

    assert response.status_code == 401


### Test the /api/v1.0/counter-bets/completed endpoint ###

def test_get_completed_won() -> None:
    session_mock = object()
    client =create_authenticated_client(session_mock)

    when(counter_bets_route).read_completed_counter_bets(session_mock, 1).thenReturn([{
        "id": 200,
        "base_bet_id": 100,
        "stake_coins": 20,
        "placed_at": datetime(2026, 4, 28, 16, 10, tzinfo=timezone.utc),
        "bet_type": "ON_TIME",
        "arrival_planned_at": datetime(2026, 4, 28, 8, 30, tzinfo=timezone.utc),
        "arrival_actual_at": datetime(2026, 4, 28, 8, 40, tzinfo=timezone.utc),  # 10 Min delay
        "status": "ARRIVED",
    }])

    response = client.get(f"{BASE_URL}/completed", headers={"X-API-KEY": API_KEY})

    assert response.status_code == 200
    assert response.json()[0]["result"] == "WON" # ON_TIME lose -> Counter Bet wins

def test_get_completed_won() -> None:
    session_mock = object()
    client =create_authenticated_client(session_mock)

    when(counter_bets_route).read_completed_counter_bets(session_mock, 1).thenReturn([{
        "id": 201,
        "base_bet_id": 101,
        "stake_coins": 20,
        "placed_at": datetime(2026, 4, 28, 16, 10, tzinfo=timezone.utc),
        "bet_type": "ON_TIME",
        "arrival_planned_at": datetime(2026, 4, 28, 8, 30, tzinfo=timezone.utc),
        "arrival_actual_at": datetime(2026, 4, 28, 8, 20, tzinfo=timezone.utc),  # 10 Min earlier
        "status": "ARRIVED",
    }])

    response = client.get(f"{BASE_URL}/completed", headers={"X-API-KEY": API_KEY})

    assert response.status_code == 200
    assert response.json()[0]["result"] == "LOST" # Late wins -> Counter Bet lose

def test_get_completed_unauthorized() -> None:
    session_mock = object()
    client =create_client(session_mock)

    response = client.get(f"{BASE_URL}/completed")

    assert response.status_code == 401