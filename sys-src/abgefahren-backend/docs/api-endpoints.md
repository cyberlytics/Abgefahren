# API-Endpunkte

## Basis

*   Base-URL: `/api/v1.0/`
*   Format: `application/json`
*   Authentifizierung: API-Key im Header `X-API-KEY: <api_key>`
*   Oeffentliche Endpunkte: `POST /auth/login`, `POST /users`
*   Geschuetzte Endpunkte: alle uebrigen Endpunkte

<details>
<summary><strong>POST /auth/login</strong></summary>

Loggt einen Benutzer ein und gibt einen API-Key zurueck.

Response-Codes:

*   `400 Bad Request`: Ungueltige Attribute oder Anfrageparameter
*   `200 OK`: Login erfolgreich
*   `401 Unauthorized`: Benutzername oder Passwort falsch

Request:

```json
{
  "username": "spieler1",
  "password": "passwort123"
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

Loggt den aktuellen Benutzer aus und invalidiert den API-Key.

Response-Codes:

*   `400 Bad Request`: Ungueltige Attribute oder Anfrageparameter
*   `200 OK`: Logout erfolgreich
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

</details>

<details>
<summary><strong>POST /users</strong></summary>

Legt einen neuen Spieler an.

Response-Codes:

*   `201 Created`: Benutzer erfolgreich angelegt
*   `400 Bad Request`: Anfrage ungueltig
*   `409 Conflict`: Benutzername existiert bereits

Request:

```json
{
  "username": "spieler1",
  "password": "passwort123",
  "profile_picture_base64": "base64-image-data"
}
```

Response:

```json
{
  "username": "spieler1",
  "available_coins": 50,
  "reward_coins": 0,
  "profile_picture_base64": "base64-image-data"
}
```

</details>

<details>
<summary><strong>GET /users</strong></summary>

Liefert das Profil des aktuell authentifizierten Spielers.

Response-Codes:

*   `200 OK`: Benutzerprofil erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

Response:

available_coins enthaelt dabei die Coins, die direkt fuer Einsaetze genutzt werden koennen. reward_coins enthaelt die Coins aus Gewinnen.

```json
{
  "username": "spieler1",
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

Liefert die oeffentlichen Profildaten eines Benutzers anhand seiner ID.

Response-Codes:

*   `200 OK`: Benutzerprofil erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig
*   `404 Not Found`: Benutzer nicht gefunden

Response:

```json
{
  "username": "spieler1",
  "profile_picture_base64": "base64-image-data",
  "reward_coins": 0
}
```

</details>

<details>
<summary><strong>GET /connections</strong></summary>

Liefert alle Verbindungen, unabhaengig davon, ob sie noch wettbar sind.

Response-Codes:

*   `200 OK`: Alle Verbindungen erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

Response:

```json
[
  {
    "connection_id": 5,
    "origin_name": "Nuernberg Hbf",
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

Liefert nur die Verbindungen, auf die noch keine Wette platziert wurde und die noch wettbar sind.

'departure_actual_at' und 'arrival_actual_at' sind immer null.


Response-Codes:

*   `200 OK`: Betable Verbindungen erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

Response:

```json
[
  {
    "connection_id": 5,
    "origin_name": "Nuernberg Hbf",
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

Liefert eine einzelne Verbindung anhand ihrer ID.

Response-Codes:

*   `200 OK`: Verbindung erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig
*   `404 Not Found`: Verbindung nicht gefunden

Response:

```json
{
  "connection_id": 5,
  "origin_name": "Nuernberg Hbf",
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

Liefert die letzte bekannte Haltestelle einer Verbindung inklusive geplanter und tatsaechlicher Ankunftszeiten.

Response-Codes:

*   `200 OK`: Haltestelleninformationen erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig
*   `404 Not Found`: Verbindung oder Haltestelleninformationen nicht gefunden

Response:

```json
{
  "id": 1,
  "connection_id": 5,
  "train_station_name": "Nuernberg Hbf",
  "arrival_planned_at": "2026-04-28T14:55:00Z",
  "arrival_actual_at": "2026-04-28T14:58:00Z"
}
```

</details>

<details>
<summary><strong>POST /bets</strong></summary>

Legt eine normale Wette auf eine offene Verbindung an. Eine eingereichte Wette kann danach nicht mehr abgebrochen werden.

Response-Codes:

*   `201 Created`: Wette erfolgreich angelegt
*   `400 Bad Request`: Ungueltige Wettparameter
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig
*   `404 Not Found`: Verbindung nicht gefunden oder nicht mehr offen
*   `409 Conflict`: Nicht genug Coins vorhanden oder fuer diese Verbindung existiert bereits eine Wette des Spielers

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

Liefert eine einzelne Wette anhand ihrer ID.

Response-Codes:

*   `200 OK`: Wette erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig
*   `404 Not Found`: Wette nicht gefunden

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

Liefert alle offenen Wetten des aktuellen Spielers.

Response-Codes:

*   `200 OK`: Offene Wetten erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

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

Liefert alle abgeschlossenen Wetten des aktuellen Spielers.

Response-Codes:

*   `200 OK`: Abgeschlossene Wetten erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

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

Legt eine Gegenwette auf eine bestehende offene Wette an. Die benoetigte `base_bet_id` wird ueber `GET /counter-bets/betable` ermittelt.

Response-Codes:

*   `201 Created`: Gegenwette erfolgreich angelegt
*   `400 Bad Request`: Gegenwette aktuell nicht erlaubt
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig
*   `404 Not Found`: Basiswette nicht gefunden
*   `409 Conflict`: Nicht genug Coins vorhanden oder Gegenwette existiert bereits bzw. kann nicht mehr abgegeben werden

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

Liefert alle Wetten anderer Spieler, auf die aktuell noch eine Gegenwette abgegeben werden kann.

Response-Codes:

*   `200 OK`: Betable Basiswetten erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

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

Liefert alle offenen Gegenwetten des aktuellen Spielers, die noch nicht abgeschlossen wurden.

Response-Codes:

*   `200 OK`: Offene Gegenwetten erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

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

Liefert alle abgeschlossenen Gegenwetten des aktuellen Spielers, bei denen die Auswertung bereits abgeschlossen ist.

Response-Codes:

*   `200 OK`: Abgeschlossene Gegenwetten erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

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

Liefert das aktuelle Leaderboard.

Response-Codes:

*   `200 OK`: Leaderboard erfolgreich geladen
*   `401 Unauthorized`: API-Key fehlt oder ist ungueltig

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