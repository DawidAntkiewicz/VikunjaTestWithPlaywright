# Vikunja E2E Test Automation (Playwright + Python)

End-to-end UI and API test suite for [Vikunja](https://vikunja.io) (open-source task manager),
built with Playwright, pytest and GitHub Actions.

> Work in progress. Sections marked TODO are filled in as the project advances.

## Tech stack

- Python 3.11+
- pytest, pytest-playwright, pytest-xdist, pytest-html
- requests (API client), axe-playwright-python (accessibility)
- Docker Compose (application under test)
- GitHub Actions (CI)
- ruff (lint and format)

## Project structure

```
Vikunja/
├── docker-compose.yml   # application under test (Vikunja + SQLite)
├── pages/               # Page Objects
├── api_client/          # thin API client used for test data setup and API tests
├── utils/               # data factories, helpers
├── tests/
│   ├── ui/              # UI tests
│   ├── api/             # API tests
│   └── hybrid/          # data via API, verification via UI
└── docs/                # roadmap, architecture notes
```

## Prerequisites

- Docker Desktop (with `docker compose`)
- Python 3.11+
- Git

## Setup

1. Create `.env` in the project root with the following content:

   ```
   VIKUNJA_JWT_SECRET=<output of: openssl rand -hex 32>
   VIKUNJA_VERSION=latest
   VIKUNJA_PUBLIC_URL=http://localhost:3456/
   BASE_URL=http://localhost:3456
   API_URL=http://localhost:3456/api/v1
   ```

   `.env` is ignored by git. Do not commit secrets.

2. Start the application: `make up` (or `docker compose up -d`). It is available at <http://localhost:3456>.
3. Install dependencies: `make install`.
4. Run tests: `make test` (smoke only: `make smoke`).

Reset application data: `make reset`.

## Test strategy

TODO

## CI

TODO

## Design decisions

TODO
