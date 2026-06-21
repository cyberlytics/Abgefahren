from collections.abc import Iterator
from datetime import datetime, timezone

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from mockito import unstub, verify, when

from api.routes import router as api_router
from api.routes import bets as bets_route
from db.base import get_session
from db.models.bets import Bet
from db.models.users import User


API_KEY = "test-api-key"
BASE_PATH = "/api/v1.0/bets"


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



def test_create_bet_returns_created_for_valid_input():
    session_mock = object()
    client = create_client(session_mock)
	#mock user
    user = User(id=1, username="alice", api_key=API_KEY)
    created_bet = Bet(
        id=1,
        user_id=1,
        connection_id=42,
        bet_type="ON_TIME",
        stake_coins=5,
        placed_at=datetime(2026, 6, 19, 12, 0, tzinfo=timezone.utc),
    )
    
    #mock function get_user_by_api_key()
    when(bets_route).get_user_by_api_key(session_mock, API_KEY).thenReturn(user)
    #mock function read_connection_status()
    when(bets_route).read_connection_status(session_mock, 42).thenReturn("OPEN")
    #mock function read_bet_by_user_and_connection()
    when(bets_route).read_bet_by_user_and_connection(session_mock, 1, 42).thenReturn(None)
    #mock function read_total_stake_coins()
    when(bets_route).read_total_stake_coins(session_mock, 1).thenReturn(10)
    #mock function store_bet()
    when(bets_route).store_bet(
        session=session_mock,
        user=user,
        connection_id=42,
        bet_type="ON_TIME",
        stake_coins=5,
    ).thenReturn(created_bet)

    #send POST request to create a bet
    response = client.post(
        BASE_PATH,
        headers={"X-API-KEY": API_KEY},
        json={
            "connection_id": 42,
            "bet_type": "ON_TIME",
            "stake_coins": 5,
        },
    )

    #assert response status code and payload
    assert response.status_code == 201
    assert response.json()["connection_id"] == 42
    assert response.json()["bet_type"] == "ON_TIME"
    assert response.json()["stake_coins"] == 5

    #verify mocked functions were called once
    verify(bets_route, times=1).get_user_by_api_key(session_mock, API_KEY)
    verify(bets_route, times=1).read_connection_status(session_mock, 42)
    verify(bets_route, times=1).read_bet_by_user_and_connection(session_mock, 1, 42)


def test_get_open_bets_returns_all_open_bets():
    session_mock = object()
    client = create_client(session_mock)
	#mock user
    user = User(id=1, username="alice", api_key=API_KEY)
    first_bet = Bet(
        id=1,
        user_id=1,
        connection_id=42,
        bet_type="ON_TIME",
        stake_coins=5,
        placed_at=datetime(2026, 6, 19, 12, 0, tzinfo=timezone.utc),
    )
    second_bet = Bet(
        id=2,
        user_id=1,
        connection_id=43,
        bet_type="LATE",
        stake_coins=10,
        placed_at=datetime(2026, 6, 19, 12, 5, tzinfo=timezone.utc),
    )

    #mock function get_user_by_api_key()
    when(bets_route).get_user_by_api_key(session_mock, API_KEY).thenReturn(user)
    #mock function read_open_bets()
    when(bets_route).read_open_bets(session_mock, 1).thenReturn([first_bet, second_bet])

    #send GET request to fetch open bets
    response = client.get(f"{BASE_PATH}/open", headers={"X-API-KEY": API_KEY})

    #assert response status code and payload
    assert response.status_code == 200
    assert response.json() == [
        {
            "id": 1,
            "connection_id": 42,
            "bet_type": "ON_TIME",
            "stake_coins": 5,
            "placed_at": "2026-06-19T12:00:00Z",
        },
        {
            "id": 2,
            "connection_id": 43,
            "bet_type": "LATE",
            "stake_coins": 10,
            "placed_at": "2026-06-19T12:05:00Z",
        },
    ]

    #verify mocked functions were called once
    verify(bets_route, times=1).get_user_by_api_key(session_mock, API_KEY)
    verify(bets_route, times=1).read_open_bets(session_mock, 1)


def test_get_completed_bets_returns_evaluated_bets():
    session_mock = object()
    client = create_client(session_mock)
	#mock user
    user = User(id=1, username="alice", api_key=API_KEY)
    completed_bets = [
        {
            "id": 11,
            "connection_id": 42,
            "bet_type": "ON_TIME",
            "stake_coins": 5,
            "status": "ARRIVED",
            "arrival_planned_at": datetime(2026, 6, 19, 12, 0, tzinfo=timezone.utc),
            "arrival_actual_at": datetime(2026, 6, 19, 12, 4, tzinfo=timezone.utc),
            "placed_at": datetime(2026, 6, 19, 10, 0, tzinfo=timezone.utc),
        },
        {
            "id": 12,
            "connection_id": 43,
            "bet_type": "ON_TIME",
            "stake_coins": 10,
            "status": "ARRIVED",
            "arrival_planned_at": datetime(2026, 6, 19, 13, 0, tzinfo=timezone.utc),
            "arrival_actual_at": datetime(2026, 6, 19, 13, 10, tzinfo=timezone.utc),
            "placed_at": datetime(2026, 6, 19, 10, 5, tzinfo=timezone.utc),
        },
    ]

    #mock function get_user_by_api_key()
    when(bets_route).get_user_by_api_key(session_mock, API_KEY).thenReturn(user)
    #mock function read_completed_bets()
    when(bets_route).read_completed_bets(session_mock, 1).thenReturn(completed_bets)

    #send GET request to fetch completed bets
    response = client.get(f"{BASE_PATH}/completed", headers={"X-API-KEY": API_KEY})

    #assert response status code and payload
    assert response.status_code == 200
    assert response.json() == [
        {
            "id": 11,
            "connection_id": 42,
            "bet_type": "ON_TIME",
            "stake_coins": 5,
            "result": "WON",
            "placed_at": "2026-06-19T10:00:00Z",
        },
        {
            "id": 12,
            "connection_id": 43,
            "bet_type": "ON_TIME",
            "stake_coins": 10,
            "result": "LOST",
            "placed_at": "2026-06-19T10:05:00Z",
        },
    ]

    #verify mocked functions were called once
    verify(bets_route, times=1).get_user_by_api_key(session_mock, API_KEY)
    verify(bets_route, times=1).read_completed_bets(session_mock, 1)


def test_get_bet_by_id_returns_existing_bet():
    session_mock = object()
    client = create_client(session_mock)
	#mock user
    user = User(id=1, username="alice", api_key=API_KEY)
    bet = Bet(
        id=7,
        user_id=1,
        connection_id=42,
        bet_type="ON_TIME",
        stake_coins=5,
        placed_at=datetime(2026, 6, 19, 12, 0, tzinfo=timezone.utc),
    )

    #mock function get_user_by_api_key()
    when(bets_route).get_user_by_api_key(session_mock, API_KEY).thenReturn(user)
    #mock function read_bet_by_id()
    when(bets_route).read_bet_by_id(session_mock, 7).thenReturn(bet)

    #send GET request to fetch a single bet
    response = client.get(f"{BASE_PATH}/7", headers={"X-API-KEY": API_KEY})

    #assert response status code and payload
    assert response.status_code == 200
    assert response.json() == {
        "user_id": 1,
        "connection_id": 42,
        "bet_type": "ON_TIME",
        "stake_coins": 5,
        "placed_at": "2026-06-19T12:00:00Z",
    }

    #verify mocked functions were called once
    verify(bets_route, times=1).get_user_by_api_key(session_mock, API_KEY)
    verify(bets_route, times=1).read_bet_by_id(session_mock, 7)



@pytest.mark.parametrize(
    ("method", "path", "payload"),
    [
        ("post", BASE_PATH, {
            "connection_id": 42,
            "bet_type": "ON_TIME",
            "stake_coins": 5,
        }),
        ("get", f"{BASE_PATH}/open", None),
        ("get", f"{BASE_PATH}/7", None),
        ("get", f"{BASE_PATH}/completed", None),
    ],
)
def test_bets_endpoints_return_401_for_invalid_api_key(
    method: str, path: str, payload: dict[str, int | str] | None
):
    session_mock = object()
    client = create_client(session_mock)

	# mock function get_user_by_api_key()
    when(bets_route).get_user_by_api_key(session_mock, "invalid-key").thenReturn(
        None
    )

    if method == "post":
        response = client.post(
            path,
            headers={"X-API-KEY": "invalid-key"},
            json=payload,
        )
    else:
        response = client.get(path, headers={"X-API-KEY": "invalid-key"})

    assert response.status_code == 401
    assert response.json() == {"detail": "API key is missing or invalid"}
