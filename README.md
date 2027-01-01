# Log Sentinel (DevSecOps MVP)

![CI](https://github.com/DrakeNiki/log-sentinel-devsecops/actions/workflows/ci.yml/badge.svg)

Lightweight FastAPI microservice for automated log ingestion, Pydantic validation, and regex-based anomaly detection. Built as a clean DevSecOps portfolio project with automated linting, security scanning, testing, and containerized deployment.

## Stack
- **Backend:** Python 3.12+ / FastAPI / Pydantic / Uvicorn
- **Testing & Quality:** Pytest / HTTPX (`TestClient`) / Ruff
- **Security:** Bandit (SAST), non-root Docker container
- **Infrastructure & CI/CD:** Docker, Docker Compose, GitHub Actions

## Quick Start

### Local (`venv`)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python -m uvicorn app.main:app --reload
```
- API root: `http://127.0.0.1:8000/`
- Swagger UI: `http://127.0.0.1:8000/docs`

### Docker Compose
```powershell
docker compose up --build -d
```
Stop the container:
```powershell
docker compose down
```

### Tests & Checks
```powershell
# Unit & API tests
python -m pytest -v

# Linting
ruff check app tests

# Security scan
bandit -r app -q
```

## API Endpoints
- `GET /` — service status and configuration flags
- `GET /health` — healthcheck endpoint
- `POST /log` — submit a log entry for anomaly analysis
- `GET /anomalies?limit=50` — retrieve detected anomalies

### Example Request (`POST /log`)
```json
{
  "timestamp": "2027-01-01T12:00:00Z",
  "level": "ERROR",
  "source": "sshd",
  "message": "Failed password for root from 192.168.1.2",
  "ip_address": "192.168.1.2"
}
```

## Limitations & Roadmap (v2)
This MVP intentionally keeps dependencies minimal to focus on core API design, testing, and CI/CD hygiene:
- **In-memory storage:** `anomalies_store` resets on every service restart. *Planned:* migration to PostgreSQL / Redis for persistence.
- **Regex-based detection:** relies on static pattern matching for attack signatures. *Planned:* ML-based anomaly detection pipeline for outlier scoring.
- **Observability & Supply Chain:** *Planned:* Prometheus `/metrics` endpoint, structured JSON logging, and Trivy container image scanning in CI.