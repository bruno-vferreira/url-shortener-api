# Quickstart

Get the API running locally in three commands:

```bash
make install
make run
curl -X POST http://localhost:8000/shorten -H "Content-Type: application/json" -d '{"url":"https://example.com"}'
```

Or with Docker:

```bash
make docker-build
make docker-up
curl -X POST http://localhost:8000/shorten -H "Content-Type: application/json" -d '{"url":"https://example.com"}'
```

Open the interactive docs at <http://localhost:8000/docs>.
