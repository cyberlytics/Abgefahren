from collections.abc import Iterator
from datetime import datetime, timezone

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mockito import unstub, when, ANY

from api.routes import router as api_router
from api.routes import counter_bets as counter_bets_route
from db.base import get_session
from db.models.connections import Connection
from db.models.users import User
from db.models.bets import Bet
from db.models.counter_bets import CounterBet

API_KEY = "valid-api-key-abc123"
BASE_URL = "/api/v1.0/counter-bets"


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

def build_counter_bet(connection_id: int, status: str = "OPEN") -> Connection:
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

def mock_authenticated_user(session_mock: object) -> None:
    when(counter_bets_route).get_user_by_api_key(session_mock, API_KEY).thenReturn(build_user())


### Test the /api/v1.0/counter-bets endpoint

def test_place_counter_bet_success() -> None:
    session_mock = object()
    client = create_client(session_mock)
    mock_authenticated_user(session_mock)
    
    when(counter_bets_route).read_counter_bet_by_user_and_base(session_mock, 1, 100).thenReturn(None)
    when(counter_bets_route).store_counter_bet(session_mock, 1, 100, 20).thenReturn(build_counter_bet())
        
    response = client.post(BASE_URL, json={
        "base_bet_id": 50,
        "stake_coins": 20,
    }, headers={"X-API-KEY": API_KEY})

    assert response.status_code == 201
    assert response.json()["base_bet_id"] == 50


    