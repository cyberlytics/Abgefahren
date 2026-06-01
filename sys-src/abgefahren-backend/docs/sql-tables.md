# Datenbank-Modell

## Tabelle: `users`

*   **id**: `BIGINT` (Primary Key, Auto-Increment)
*   **username**: `VARCHAR(255)` (Eindeutiger Spielername, Not Null, Unique)
*   **profile_picture_base64**: LONGTEXT (Base64 kodiertes Bild)
*   **api_key**: `VARCHAR(255)` (Key fuer REST-API)
*   **password_hash**: `VARCHAR(255)` (Optional fuer spaetere Authentifizierung)

## Tabelle: `connections`

*   **id**: `BIGINT` (Primary Key, Auto-Increment)
*   **vgn_connection_id**: `VARCHAR(255)` (Externe Kennung aus der VGN-API, Unique)
*   **origin_name**: `VARCHAR(255)` (Start-Haltestelle, Not Null)
*   **destination_name**: `VARCHAR(255)` (Ziel-Haltestelle, Not Null)
*   **departure_planned_at**: `DATETIME` (Geplante Abfahrt, Not Null)
*   **arrival_planned_at**: `DATETIME` (Geplante Ankunft, Not Null)
*   **departure_actual_at**: `DATETIME` (Tatsaechliche Abfahrt)
*   **arrival_actual_at**: `DATETIME` (Tatsaechliche Ankunft)
*   **line_name**: `VARCHAR(255)` (Linie oder Produktname)
*   **status**: `ENUM('OPEN', 'IN_PROGRESS', 'ARRIVED', 'CANCELED')` (Not Null, Default: 'OPEN')
*   **updated_at**: `TIMESTAMP` (Not Null)

## Tabelle: `connection_train_stations`

*   **id**: `BIGINT` (Primary Key, Auto-Increment)
*   **connection_id**: `BIGINT` (Foreign Key zu `connections.id`, Not Null)
*   **train_station_name**: `VARCHAR(255)` (Erfasste aktuelle Haltestelle, Not Null)
*   **arrival_planned_at**: `DATETIME` (Geplante Ankunft, Not Null)
*   **arrival_actual_at**: `DATETIME` (Tatsaechliche Ankunft, Not Null)

## Tabelle: `bets`

*   **id**: `BIGINT` (Primary Key, Auto-Increment)
*   **user_id**: `BIGINT` (Foreign Key zu `users.id`, Not Null)
*   **connection_id**: `BIGINT` (Foreign Key zu `connections.id`, Not Null)
*   **bet_type**: `ENUM('ON_TIME', 'LATE')` (Not Null) Zuspät ab 5:59 Minuten (wird evtl. noch angepasst)
*   **stake_coins**: `INT` (Not Null, nur Werte 1, 5, 10, 20)
*   **placed_at**: `TIMESTAMP` (Not Null)

## Tabelle: `counter_bets`

Gegenwetten sind nur moeglich wenn die connections.status == 'OPEN' ist.

*   **id**: `BIGINT` (Primary Key, Auto-Increment)
*   **base_bet_id**: `BIGINT` (Foreign Key zu `bets.id`, Not Null)
*   **user_id**: `BIGINT` (Foreign Key zu `users.id`, Not Null)
*   **stake_coins**: `INT` (Not Null, Default: 20) Maximal 20 Coins pro Gegenwette.
*   **placed_at**: `TIMESTAMP` (Not Null)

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