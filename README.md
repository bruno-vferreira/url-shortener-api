# URL Shortener API

A minimal RESTful URL shortener built with **FastAPI**, **SQLAlchemy 2.0**, **Pydantic V2** and **SQLite**. Developed as a postgraduate mini-project with the support of generative AI.

## Features

- Create short links from long URLs (cryptographically secure 6-character slugs)
- 302 redirect with click counting
- Per-link statistics
- Paginated link listing
- Link deletion
- Health check endpoint
- Full pytest suite with isolated in-memory database
- Docker / docker-compose ready

## Tech Stack

| Component | Version |
|-----------|---------|
| Python | 3.13 |
| FastAPI | 0.115.6 |
| SQLAlchemy | 2.0.36 |
| Pydantic | 2.10.4 |
| SQLite | bundled |
| Pytest | 8.3.4 |

## Project Structure

```
url-shortener-api/
├── app/
│   ├── main.py            # FastAPI app and router registration
│   ├── database.py        # Engine, SessionLocal, get_db, Base
│   ├── models.py          # SQLAlchemy ORM models
│   ├── schemas.py         # Pydantic V2 request/response schemas
│   ├── crud.py            # Database access layer
│   ├── utils.py           # Slug generator (uses `secrets`)
│   └── routers/
│       ├── health.py      # GET /health
│       ├── links.py       # POST /shorten, GET /links, GET /stats/{slug}, DELETE /links/{slug}
│       └── redirect.py    # GET /{slug}  (registered last on purpose)
├── tests/                 # Pytest suite with in-memory SQLite
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── requirements.txt
└── README.md
```

## Installation

Requires **Python 3.13**.

```bash
make install        # creates .venv and installs dependencies
make run            # starts the API at http://localhost:8000
make test           # runs the pytest suite
```

Manual setup (without `make`):

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The interactive Swagger UI is available at <http://localhost:8000/docs>.

## Running with Docker

```bash
make docker-build   # build the image
make docker-up      # start the API in the background on port 8000
make docker-down    # stop and remove the container
```

The SQLite database file is persisted to `./data/app.db` on the host through a bind mount.

## Endpoints

| Method | Path             | Description                                    | Success Status |
|--------|------------------|------------------------------------------------|----------------|
| GET    | `/health`        | Liveness probe                                 | 200 |
| POST   | `/shorten`       | Create a shortened link                        | 201 |
| GET    | `/links`         | List all links (paginated via `skip`, `limit`) | 200 |
| GET    | `/stats/{slug}`  | Get stats for a slug                           | 200 |
| DELETE | `/links/{slug}`  | Delete a link                                  | 204 |
| GET    | `/{slug}`        | Redirect to the original URL                   | 302 |

## cURL Examples

**Create a short link**

```bash
curl -X POST http://localhost:8000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com/some/very/long/path"}'
```

Response:

```json
{
  "slug": "aB3xZ9",
  "short_url": "http://localhost:8000/aB3xZ9",
  "original_url": "https://www.example.com/some/very/long/path"
}
```

**Follow the redirect** (use `-L` to actually follow it)

```bash
curl -IL http://localhost:8000/aB3xZ9
```

**Get statistics**

```bash
curl http://localhost:8000/stats/aB3xZ9
```

**List links with pagination**

```bash
curl "http://localhost:8000/links?skip=0&limit=10"
```

**Delete a link**

```bash
curl -X DELETE http://localhost:8000/aB3xZ9 -i
# Note: deletion uses /links/{slug}
curl -X DELETE http://localhost:8000/links/aB3xZ9 -i
```

**Health check**

```bash
curl http://localhost:8000/health
```

## Testing

The test suite uses an in-memory SQLite database with `StaticPool` to share the same connection across sessions, and a `pytest` fixture with `autouse=True` that creates and drops all tables for every test. The FastAPI `get_db` dependency is overridden via `app.dependency_overrides`.

```bash
make test
```

## Configuration

| Variable        | Default                  | Description                                     |
|-----------------|--------------------------|-------------------------------------------------|
| `DATABASE_URL`  | `sqlite:///./app.db`     | SQLAlchemy connection URL                       |

## License

Academic / educational use.
