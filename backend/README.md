# VenomWeave Backend

This is the backend service for the VenomWeave CI/CD Pipeline Poisoning Detection platform, built with FastAPI, PostgreSQL, and SQLAlchemy.

## Prerequisites:

- Docker and Docker Compose
- Or Python 3.11+ and PostgreSQL installed locally

## Quickstart (Docker)

The easiest way to start the backend is using Docker Compose:

```bash
docker compose up --build
```

This will spin up:
- FastAPI backend on `http://localhost:8000`
- PostgreSQL database
- Redis cache

Access the interactive API documentation at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Local Setup (Without Docker)

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Or `venv\Scripts\activate` on Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   Copy `.env.example` to `.env` and update the `DATABASE_URL` to point to your local PostgreSQL instance.

4. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

## Running Tests

To run the unit tests:

```bash
pytest
```

## Features

- **JWT Authentication**: Secure user registration and login.
- **Repository Management**: Track GitHub/GitLab repositories.
- **Pipeline Scanning**: Submit CI/CD pipeline code for analysis.
- **Detection Engine**: Rule-based detection for malicious execution, typosquatting, and unpinned actions.
- **Risk Engine**: Centralized risk scoring system.
- **Webhooks**: Endpoint to receive and process GitHub push events.
- **Dashboard APIs**: Summary metrics for frontend integration.
