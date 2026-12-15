# INFSCP-GROUP5 - CargoHub

CargoHub is a warehouse management API, built with FastAPI and PostgreSQL.

## Requirements

- Python 3.14
- Docker with Docker Compose

## Dependencies

The Python packages are listed in `requirements.txt`:

- `fastapi` and `uvicorn`: the API and the server that runs it
- `sqlalchemy` and `psycopg`: reading and writing the PostgreSQL database
- `pydantic`: validating requests and responses
- `python-dotenv`: reading the `.env` file
- `pytest`: running the tests

Install them with:

```bash
pip install -r requirements.txt
```

## Configuration

The project needs a `.env` file.

It contains the settings of the database (`DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`,
`DB_NAME`) and of the API (`API_HOST`, `API_PORT`).

## Database

The database is PostgreSQL 19 and runs in Docker. Start it with:

```bash
docker compose up -d
```

This starts the database on `localhost:5432`.
There are no scripts to run by hand. When the API starts, it creates the tables that are
missing and fills the empty ones with the JSON files in the `data` folder. A table that already has data is skipped, so starting the API again does not add the data twice.

Set `SEED_DATA=false` in `.env` to create missing tables without importing fixture data.
Use this for custom datasets or to keep a deliberately emptied table empty across restarts.
Inventory rows reference items and locations. PostgreSQL generates inventory IDs because
`inventory.json` only identifies rows by item and location.

### Docker

We only use Docker for the database. The containers are described in `compose.yml`, which
is handed in with the code. There is no `Dockerfile`, because the container uses an
existing image `postgres:9`

## Running the API

1. Install the [dependencies](#dependencies).
2. Place the [`.env` file](#configuration).
3. Start the [database](#database).
4. Start the API:

```bash
python src/main.py
```

The API runs on http://localhost:8000.
The Swagger documentation with all endpoints is on http://localhost:8000/docs.

## Testing

Run the tests from the root of the project:

```bash
pytest
```

The tests in `tests/integration` need the database container to be running. They use their
own database called `database_test`, so the real data is never touched.

## Project structure

We have structured the project in layers. A request goes through them from top to bottom.

| Layer      | Folder           | Responsibility                                          |
|------------|------------------|---------------------------------------------------------|
| Routes     | `src/routes`     | Receives the HTTP request and returns the response      |
| Service    | `src/service`    | Business rules, logging and "not found" errors          |
| Repository | `src/repository` | Reads from and writes to the database with SQLAlchemy   |

The entities are in `src/entity`, the request and response models in `src/dto`, and the
tests in `tests`.
