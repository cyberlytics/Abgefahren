# Database Model

## Table: `users`

*   **id**: `BIGINT` (Primary key, auto-increment)
*   **username**: `VARCHAR(255)` (Unique player name, not null, unique)
*   **profile_picture_base64**: LONGTEXT (Base64-encoded image)
*   **api_key**: `VARCHAR(255)` (Key for the REST API)
*   **password_hash**: `VARCHAR(255)` (Optional for later authentication)

## Table: `connections`

*   **id**: `BIGINT` (Primary key, auto-increment)
*   **vgn_connection_id**: `VARCHAR(255)` (External identifier from the VGN API, unique)
*   **origin_name**: `VARCHAR(255)` (Origin station, not null)
*   **destination_name**: `VARCHAR(255)` (Destination station, not null)
*   **departure_planned_at**: `DATETIME` (Planned departure, not null)
*   **arrival_planned_at**: `DATETIME` (Planned arrival, not null)
*   **departure_actual_at**: `DATETIME` (Actual departure)
*   **arrival_actual_at**: `DATETIME` (Actual arrival)
*   **line_name**: `VARCHAR(255)` (Line or product name)
*   **status**: `ENUM('OPEN', 'IN_PROGRESS', 'ARRIVED', 'CANCELED')` (Not null, default: 'OPEN')
*   **updated_at**: `TIMESTAMP` (Not null)

## Table: `connection_train_stations`

*   **id**: `BIGINT` (Primary key, auto-increment)
*   **connection_id**: `BIGINT` (Foreign key to `connections.id`, not null)
*   **train_station_name**: `VARCHAR(255)` (Recorded current station, not null)
*   **arrival_planned_at**: `DATETIME` (Planned arrival, not null)
*   **arrival_actual_at**: `DATETIME` (Actual arrival, not null)

## Table: `bets`

*   **id**: `BIGINT` (Primary key, auto-increment)
*   **user_id**: `BIGINT` (Foreign key to `users.id`, not null)
*   **connection_id**: `BIGINT` (Foreign key to `connections.id`, not null)
*   **bet_type**: `ENUM('ON_TIME', 'LATE')` (Not null) Delayed from 5:59 minutes onward (may still be adjusted)
*   **stake_coins**: `INT` (Not null, only values 1, 5, 10, 20)
*   **placed_at**: `TIMESTAMP` (Not null)

## Table: `counter_bets`

Counter bets are only possible if `connections.status == 'OPEN'`.

*   **id**: `BIGINT` (Primary key, auto-increment)
*   **base_bet_id**: `BIGINT` (Foreign key to `bets.id`, not null)
*   **user_id**: `BIGINT` (Foreign key to `users.id`, not null)
*   **stake_coins**: `INT` (Not null, default: 20) Maximum of 20 coins per counter bet.
*   **placed_at**: `TIMESTAMP` (Not null)

```mermaid
erDiagram
	USERS {
		BIGINT id PK
		VARCHAR username
		VARCHAR api_key
		VARCHAR password_hash
	}

	CONNECTIONS {
		BIGINT id PK
		VARCHAR vgn_connection_id
		VARCHAR origin_name
		VARCHAR destination_name
		DATETIME departure_planned_at
		DATETIME arrival_planned_at
		DATETIME departure_actual_at
		DATETIME arrival_actual_at
		VARCHAR line_name
		ENUM status
		TIMESTAMP updated_at
	}

	CONNECTION_TRAIN_STATIONS {
		BIGINT id PK
		BIGINT connection_id FK
		VARCHAR train_station_name
		DATETIME arrival_planned_at
		DATETIME arrival_actual_at
	}

	BETS {
		BIGINT id PK
		BIGINT user_id FK
		BIGINT connection_id FK
		ENUM bet_type
		INT stake_coins
		TIMESTAMP placed_at
	}

	COUNTER_BETS {
		BIGINT id PK
		BIGINT base_bet_id FK
		BIGINT user_id FK
		INT stake_coins
		TIMESTAMP placed_at
	}

	USERS ||--o{ BETS : places
	CONNECTIONS ||--o{ BETS : has
	BETS ||--o{ COUNTER_BETS : receives
	CONNECTIONS ||--o{ CONNECTION_TRAIN_STATIONS : has
```