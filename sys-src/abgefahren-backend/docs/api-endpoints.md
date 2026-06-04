# API Endpoints

## Basics

*   Base URL: `/api/v1.0/`
*   Format: `application/json`
*   Authentication: API key in the header `X-API-KEY: <api_key>`
*   Public endpoints: `POST /auth/login`, `POST /users`
*   Protected endpoints: all remaining endpoints

<details>
<summary><strong>POST /auth/login</strong></summary>

Logs in a user and returns an API key.

Response codes:

*   `400 Bad Request`: Invalid attributes or request parameters
*   `200 OK`: Login successful
*   `401 Unauthorized`: Username or password is incorrect

Request:

```json
{
  "username": "player1",
  "password": "password123"
}
```

Response:

```json
{
  "api_key": "generated-api-key"
}
```

</details>

<details>
<summary><strong>POST /auth/logout</strong></summary>

Logs out the current user and invalidates the API key.

Response codes:

*   `400 Bad Request`: Invalid attributes or request parameters
*   `200 OK`: Logout successful
*   `401 Unauthorized`: API key is missing or invalid

</details>

<details>
<summary><strong>POST /users</strong></summary>

Creates a new player.

Response codes:

*   `201 Created`: User created successfully
*   `400 Bad Request`: Invalid request
*   `409 Conflict`: Username already exists

Request:

```json
{
  "username": "player1",
  "password": "password123",
  "profile_picture_base64": "base64-image-data"
}
```

Response:

```json
{
  "username": "player1",
  "available_coins": 50,
  "reward_coins": 0,
  "profile_picture_base64": "base64-image-data"
}
```

</details>

<details>
<summary><strong>GET /users</strong></summary>

Returns the profile of the currently authenticated player.

Response codes:

*   `200 OK`: User profile loaded successfully
*   `401 Unauthorized`: API key is missing or invalid

Response:

`available_coins` contains the coins that can be used directly for bets. `reward_coins` contains the coins won from rewards.

```json
{
  "username": "player1",
  "available_coins": 50,
  "reward_coins": 0,
  "bet_count": 1,
  "counter_bets_spend_coins": 25,
  "profile_picture_base64": "base64-image-data"
}
```

</details>

<details>
<summary><strong>GET /users/{user_id}</strong></summary>

Returns the public profile data of a user by their ID.

Response codes:

*   `200 OK`: User profile loaded successfully
*   `401 Unauthorized`: API key is missing or invalid
*   `404 Not Found`: User not found

Response:

```json
{
  "username": "player1",
  "profile_picture_base64": "base64-image-data",
  "reward_coins": 0
}
```

</details>

<details>
<summary><strong>GET /connections</strong></summary>

Returns all connections, regardless of whether they are still available for betting.

Response codes:

*   `200 OK`: All connections loaded successfully
*   `401 Unauthorized`: API key is missing or invalid

Response:

```json
[
  {
    "connection_id": 5,
    "origin_name": "Nuremberg Central Station",
    "destination_name": "Erlangen",
    "departure_planned_at": "2026-04-28T14:30:00Z",
    "arrival_planned_at": "2026-04-28T14:55:00Z",
    "departure_actual_at": null,
    "arrival_actual_at": null,
    "line_name": "RE 20",
    "status": "OPEN",
    "updated_at": "2026-04-28T13:55:00Z"
  },
  ...
]
```

</details>

<details>
<summary><strong>GET /connections/betable</strong></summary>

Returns only the connections for which no bet has been placed yet and that are still available for betting.

`departure_actual_at` and `arrival_actual_at` are always `null`.

Response codes:

*   `200 OK`: Betable connections loaded successfully
*   `401 Unauthorized`: API key is missing or invalid

Response:

```json
[
  {
    "connection_id": 5,
    "origin_name": "Nuremberg Central Station",
    "destination_name": "Erlangen",
    "departure_planned_at": "2026-04-28T14:30:00Z",
    "arrival_planned_at": "2026-04-28T14:55:00Z",
    "departure_actual_at": null,
    "arrival_actual_at": null,
    "line_name": "RE 20",
    "status": "OPEN",
    "updated_at": "2026-04-28T13:55:00Z"
  },
  ...
]
```

</details>

<details>
<summary><strong>GET /connections/{connection_id}</strong></summary>

Returns a single connection by its ID.

Response codes:

*   `200 OK`: Connection loaded successfully
*   `401 Unauthorized`: API key is missing or invalid
*   `404 Not Found`: Connection not found

Response:

```json
{
  "connection_id": 5,
  "origin_name": "Nuremberg Central Station",
  "destination_name": "Erlangen",
  "departure_planned_at": "2026-04-28T14:30:00Z",
  "arrival_planned_at": "2026-04-28T14:55:00Z",
  "departure_actual_at": "2026-04-28T14:32:00Z",
  "arrival_actual_at": "2026-04-28T14:58:00Z",
  "line_name": "RE 20",
  "status": "ARRIVED",
  "updated_at": "2026-04-28T13:55:00Z"
}
```

</details>

<details>
<summary><strong>GET /connections/{connection_id}/last-train-station</strong></summary>

Returns the last known station of a connection, including planned and actual arrival times.

Response codes:

*   `200 OK`: Station information loaded successfully
*   `401 Unauthorized`: API key is missing or invalid
*   `404 Not Found`: Connection or station information not found

Response:

```json
{
  "id": 1,
  "connection_id": 5,
  "train_station_name": "Nuremberg Central Station",
  "arrival_planned_at": "2026-04-28T14:55:00Z",
  "arrival_actual_at": "2026-04-28T14:58:00Z"
}
```

</details>

<details>
<summary><strong>POST /bets</strong></summary>

Creates a regular bet on an open connection. Once submitted, a bet can no longer be canceled.

Response codes:

*   `201 Created`: Bet created successfully
*   `400 Bad Request`: Invalid bet parameters
*   `401 Unauthorized`: API key is missing or invalid
*   `404 Not Found`: Connection not found or no longer open
*   `409 Conflict`: Not enough coins available or a bet from the player already exists for this connection

Request:

```json
{
  "connection_id": 5,
  "bet_type": "ON_TIME",
  "stake_coins": 10
}
```

Response:

```json
{
  "id": 100,
  "connection_id": 5,
  "bet_type": "ON_TIME",
  "stake_coins": 10,
  "placed_at": "2026-04-28T13:00:00Z"
}
```

</details>

<details>
<summary><strong>GET /bets/{base_bet_id}</strong></summary>

Returns a single bet by its ID.

Response codes:

*   `200 OK`: Bet loaded successfully
*   `401 Unauthorized`: API key is missing or invalid
*   `404 Not Found`: Bet not found

Response:

```json
{
  "user_id": 12,
  "connection_id": 5,
  "bet_type": "ON_TIME",
  "stake_coins": 10,
  "placed_at": "2026-04-28T13:00:00Z"
}
```

</details>

<details>
<summary><strong>GET /bets/open</strong></summary>

Returns all open bets of the current player.

Response codes:

*   `200 OK`: Open bets loaded successfully
*   `401 Unauthorized`: API key is missing or invalid

Response:

```json
[
  {
    "id": 100,
    "connection_id": 5,
    "bet_type": "ON_TIME",
    "stake_coins": 10,
    "placed_at": "2026-04-28T13:00:00Z"
  },
  ...
]
```

</details>

<details>
<summary><strong>GET /bets/completed</strong></summary>

Returns all completed bets of the current player.

Response codes:

*   `200 OK`: Completed bets loaded successfully
*   `401 Unauthorized`: API key is missing or invalid

Response:

```json
[
  {
    "id": 101,
    "connection_id": 8,
    "bet_type": "LATE",
    "stake_coins": 20,
    "result": "WON",
    "placed_at": "2026-04-27T11:45:00Z"
  },
  ...
]
```

</details>

<details>
<summary><strong>POST /counter-bets</strong></summary>

Creates a counter bet on an existing open bet. The required `base_bet_id` can be determined via `GET /counter-bets/betable`.

Response codes:

*   `201 Created`: Counter bet created successfully
*   `400 Bad Request`: Counter bet is currently not allowed
*   `401 Unauthorized`: API key is missing or invalid
*   `404 Not Found`: Base bet not found
*   `409 Conflict`: Not enough coins available, or the counter bet already exists or can no longer be placed

Request:

```json
{
  "base_bet_id": 100,
  "stake_coins": 20
}
```

Response:

```json
{
  "id": 200,
  "base_bet_id": 100,
  "stake_coins": 20,
  "placed_at": "2026-04-28T16:10:00Z"
}
```

</details>

<details>
<summary><strong>GET /counter-bets/betable</strong></summary>

Returns all bets from other players for which a counter bet can still currently be placed.

Response codes:

*   `200 OK`: Betable base bets loaded successfully
*   `401 Unauthorized`: API key is missing or invalid

Response:

```json
[
  {
    "base_bet_id": 100,
    "user_id": 12,
    "connection_id": 5,
    "stake_coins": 10
  },
  ...
]
```

</details>

<details>
<summary><strong>GET /counter-bets/open</strong></summary>

Returns all open counter bets of the current player that have not yet been completed.

Response codes:

*   `200 OK`: Open counter bets loaded successfully
*   `401 Unauthorized`: API key is missing or invalid

Response:

```json
[
  {
    "id": 200,
    "base_bet_id": 100,
    "stake_coins": 20,
    "placed_at": "2026-04-28T16:10:00Z"
  },
  ...
]
```

</details>

<details>
<summary><strong>GET /counter-bets/completed</strong></summary>

Returns all completed counter bets of the current player for which evaluation has already been finished.

Response codes:

*   `200 OK`: Completed counter bets loaded successfully
*   `401 Unauthorized`: API key is missing or invalid

Response:

```json
[
  {
    "id": 200,
    "base_bet_id": 100,
    "stake_coins": 20,
    "result": "LOST",
    "placed_at": "2026-04-28T16:10:00Z"
  },
  ...
]
```

</details>

<details>
<summary><strong>GET /leaderboard</strong></summary>

Returns the current leaderboard.

Response codes:

*   `200 OK`: Leaderboard loaded successfully
*   `401 Unauthorized`: API key is missing or invalid

Response:

```json
[
  {
    "rank": 1,
    "user_id": 10,
  },
  {
    "rank": 2,
    "user_id": 12,
  },
  ...
]
```

</details>