# Two-Tier Flask and MySQL Application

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
docker compose up --build -d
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

| Flask variable | Default in Compose | Purpose |
| --- | --- | --- |
| `DB_HOST` | `db` | MySQL service hostname |
| `DB_USER` | `root` | MySQL user |
| `DB_PASSWORD` | Local demo password | Must match the configured MySQL user's password |
| `DB_NAME` | `mydb` | Database selected by Flask |

The checked-in root credentials are for local development. For a shared deployment, use a dedicated application user and supply credentials outside version control.

## Troubleshooting

```bash
docker compose ps
docker compose logs --tail=50 web db
```

- **Port `5000` is already in use.** Change the Compose port mapping to `"5001:5000"` and open `http://localhost:5001`.
- **The home page shows a database connection error.** Check the `db` logs and verify that the Flask credentials match the MySQL user. MySQL applies its initialization settings when it creates a fresh data directory. Editing `MYSQL_ROOT_PASSWORD` in Compose won’t change the password in an existing volume.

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
| [`requirements.txt`](requirements.txt) | Lists Flask and MySQL Connector/Python |
