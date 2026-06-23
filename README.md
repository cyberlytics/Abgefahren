# Abgefahren

Abgefahren is a web based application which allows players to bet on regional public train connections in the Nuremberg metropolitan area on whether they are on time or delayed. Each day players can distribute a set of virtual coins on randomly selected connections. The player's goal is to maximize their winnings and be first place on the leaderboard.

The web app is composed of a frontend utilizing the [Vue.js](https://vuejs.org/) framework, a backend server written in [Python](https://www.python.org/) providing a JSON-based RESTful API and a [MySQL](https://www.mysql.com/) database holding the application data (players, connections and bets). All these components are containerized with [Docker](https://www.docker.com/) and orchestrated via [Docker Compose](https://docs.docker.com/compose/). 

## Deployment

**Prerequisites:** Docker and Docker Compose must be installed.

**Start:** To start the Docker containers, simply run the following command:

```powershell
cd sys-src/
docker compose up
```

## Development

**Backend:** see [file](sys-src/abgefahren-backend/README.md).

**Frontend:** see [file](sys-src/abgefahren-frontend/README.md).

## License

See [file](LICENSE) for mor information.