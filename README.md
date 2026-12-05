# Two-Tier Flask and MySQL Application

[![Compose integration test](https://github.com/Jamesvean/two-tier-flask-mysql/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Jamesvean/two-tier-flask-mysql/actions/workflows/ci.yml)

A Docker Compose project that connects a Python Flask web application to a MySQL database. Opening the home page runs a SQL query and displays the result in the browser, demonstrating that the two containers can communicate.

## Architecture

| Tier | Compose service | Technology | Role |
| --- | --- | --- | --- |
| Web | `web` | Python 3.12, Flask, MySQL Connector/Python | Serves HTTP requests on port `5000` and queries MySQL |
| Database | `db` | MySQL 8.4 | Runs the database and stores its data in the `mysql_data` volume |

Flask connects to MySQL using `db` as the hostname on the Compose network. Compose waits for the MySQL health check to pass before starting the web service. Only the Flask port is published to the host.

## Quick start

Install Docker with the Docker Compose plugin, then run:

```bash
git clone https://github.com/Jamesvean/two-tier-flask-mysql.git
cd two-tier-flask-mysql
cp .env.example .env
```

Set distinct, non-empty values for `MYSQL_PASSWORD` and `MYSQL_ROOT_PASSWORD` in `.env`, then start both services:

```bash
docker compose up --build -d --wait
docker compose ps
```

Open [http://localhost:5000](http://localhost:5000). A successful database connection displays **Two-Tier Application Connected Successfully!**

## Verify both tiers

| Endpoint | What it verifies |
| --- | --- |
| `GET /` | Flask can connect to MySQL and execute a SQL query. Check the response body for the success message. |
| `GET /health` | The Flask process is responding. Returns HTTP `200` with `{"status":"healthy"}`. |

```bash
curl http://localhost:5000/
curl --fail http://localhost:5000/health
```

Use `/` to verify the database connection. The `/health` route checks Flask only, and the home page can still return HTTP `200` when it displays a database connection error.

## Configuration

| Variable in `.env` | Purpose |
| --- | --- |
| `MYSQL_DATABASE` | Database MySQL creates on first startup |
| `MYSQL_USER` | Dedicated application user, set to `appuser` in the example |
| `MYSQL_PASSWORD` | Application user's password, also passed to Flask as `DB_PASSWORD` |
| `MYSQL_ROOT_PASSWORD` | MySQL administrator password, passed only to the database service |

Keep local values in the ignored `.env` file. Replace any password previously used from the old committed configuration wherever it was reused.

## Integration tests

[GitHub Actions](.github/workflows/ci.yml) starts both services on pushes to `main` and on pull requests. It generates temporary database passwords, checks `/health`, and verifies the success message from `/`. It prints container logs on failure and removes the temporary database volume after the job.

## Troubleshooting

```bash
docker compose ps
docker compose logs --tail=50 web db
```

- **Port `5000` is already in use.** Change the Compose port mapping to `"5001:5000"` and open `http://localhost:5001`.
- **The home page shows a database connection error.** Check the `db` logs and verify that the Flask credentials match the MySQL user. MySQL applies its initialization settings when it creates a fresh data directory. If you used an older version, create the configured database user and update passwords in the existing MySQL instance to preserve its data. For disposable development data, `docker compose down -v` resets the volume so MySQL can initialize from `.env` on the next startup.

## Stop the application

```bash
docker compose down
```

This preserves the `mysql_data` volume. Running `docker compose down -v` also deletes the volume and its database data.

## Repository files

| File | Purpose |
| --- | --- |
| [`app.py`](app.py) | Flask routes and MySQL query |
| [`Dockerfile`](Dockerfile) | Builds the Flask image from `python:3.12-slim` |
| [`docker-compose.yml`](docker-compose.yml) | Defines both services, the database health check, and the data volume |
| [`.env.example`](.env.example) | Template for local database configuration |
| [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | Compose integration tests |
| [`requirements.txt`](requirements.txt) | Lists Flask and MySQL Connector/Python |
