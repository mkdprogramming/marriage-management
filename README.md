# 💍 Marriage Management

![Python](https://img.shields.io/badge/Python-3.12-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688) ![Docker](https://img.shields.io/badge/Docker-ready-2496ED) ![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF) ![License: MIT](https://img.shields.io/badge/License-MIT-green)

Wedding / event management: events, guests, RSVP, budget tracking and a **seating planner** that keeps families together at tables of 8. Static HTML dashboard at `/ui/`.

## What it does
- Track events with a total budget in BDT; add expenses and see remaining budget live.
- Guest list with RSVP (`yes` / `no` / `pending`); filter by RSVP status.
- `GET /seating` plans tables from confirmed (`yes`) guests, grouping by family.

## Features
- [x] Events, guests, RSVP, budget tracker
- [x] Seating planner (family-grouping algorithm)
- [x] Static dashboard page
- [x] Docker + CI

## Architecture
```
Browser /ui/ ──▶ FastAPI (src/main.py) ──▶ seating.py (family grouping)
                                        └─▶ in-memory EVENTS / GUESTS / EXPENSES
```
In-memory stores keep the demo simple; swap in SQLite by replacing the lists in `src/main.py`.

## Tech Stack
| Layer | Choice |
|---|---|
| API | FastAPI + Pydantic |
| Planner | Deterministic seating algorithm |
| Frontend | Static HTML/JS (`static/index.html`) |
| Tests | pytest + FastAPI TestClient |
| DevOps | Docker, docker-compose, GitHub Actions |

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --reload   # http://localhost:8000  ·  docs at /docs  ·  UI at /ui/
pytest -q
```

## Docker
```bash
docker build -t marriage-management .
docker run -p 8000:8000 marriage-management
# or: docker compose up --build
```

## API Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET/POST | `/events` | List / add events |
| GET/POST | `/guests` | List (filter `?rsvp=`) / add guests |
| POST | `/rsvp/{guest_id}` | Update RSVP |
| GET/POST | `/budget` | Budget vs spent / add expense |
| GET | `/seating?table_size=8` | Seating plan |

## Project Structure
```
marriage-management/
├── src/main.py src/seating.py
├── static/index.html
├── tests/test_main.py
├── Dockerfile docker-compose.yml .github/workflows/ci.yml
├── requirements.txt .env.example
└── README.md LICENSE
```

## Roadmap
- [ ] Vendors (caterer, photographer, decorator) tracking
- [ ] SQLite persistence + invitations
- [ ] SMS/WhatsApp RSVP reminders

## License
MIT — see `LICENSE`.

---

Built by Md Muktadir Rahman — AI Software Engineer | DevOps
