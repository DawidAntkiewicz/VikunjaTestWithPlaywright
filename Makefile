.PHONY: up down reset logs install test smoke lint

up:
	docker compose up -d

down:
	docker compose down

reset:
	docker compose down -v

logs:
	docker compose logs -f vikunja

install:
	python3 -m venv .venv
	.venv/bin/pip install -r requirements.txt
	.venv/bin/playwright install chromium

test:
	.venv/bin/pytest

smoke:
	.venv/bin/pytest -m smoke

lint:
	.venv/bin/ruff check . && .venv/bin/ruff format --check .
