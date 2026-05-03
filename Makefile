.PHONY: install run test clean docker-build docker-up docker-down

PYTHON ?= python3.13
VENV   ?= .venv
PIP     = $(VENV)/bin/pip
UVICORN = $(VENV)/bin/uvicorn
PYTEST  = $(VENV)/bin/pytest

install:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

run:
	$(UVICORN) app.main:app --reload --host 0.0.0.0 --port 8000

test:
	$(PYTEST) -v

clean:
	rm -rf $(VENV) .pytest_cache __pycache__ .coverage htmlcov
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	rm -f *.db

docker-build:
	docker compose build

docker-up:
	docker compose up -d

docker-down:
	docker compose down
