# JobBoard API

A RESTful job board API built with Django 5, Django REST Framework, PostgreSQL, Celery, and Redis. Supports job posting, applications, semantic search, and role-based access for employers and job seekers.

Built as a portfolio project demonstrating production-grade backend architecture.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.1-green)
![DRF](https://img.shields.io/badge/DRF-3.15-red)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![Docker](https://img.shields.io/badge/Docker-Compose-blue)

---

## Features

- **Authentication** — JWT-based auth with role separation (Employer / Job Seeker)
- **Job Listings** — Full CRUD for employers with category, location, salary range, and experience level filtering
- **Applications** — Job seekers can apply with cover letters and CV uploads; employers can review and update status
- **Search & Filtering** — Full-text search on job titles and descriptions with DRF filters for location, category, salary, and experience
- **Background Tasks** — Celery + Redis for async email notifications (application received, status changed)
- **Pagination** — Cursor-based pagination for scalable listing endpoints
- **API Documentation** — Auto-generated OpenAPI/Swagger docs via drf-spectacular
- **Dockerised** — Full Docker Compose setup with PostgreSQL, Redis, Celery worker, and Django

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | Django 5.1, Django REST Framework 3.15 |
| Database | PostgreSQL 16 |
| Cache / Broker | Redis 7 |
| Task Queue | Celery 5 |
| Auth | djangorestframework-simplejwt |
| Docs | drf-spectacular (OpenAPI 3.0) |
| Testing | pytest, pytest-django, factory-boy |
| Containerisation | Docker, Docker Compose |

## Architecture

```
jobboard/
├── config/                 # Project settings, URLs, ASGI/WSGI
│   ├── settings/
│   │   ├── base.py         # Shared settings
│   │   ├── development.py  # Dev overrides
│   │   └── production.py   # Prod overrides
│   ├── urls.py
│   ├── celery.py
│   └── wsgi.py
├── apps/
│   ├── accounts/           # User model, JWT auth, registration
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── tests/
│   ├── jobs/               # Job listings CRUD, search, filtering
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── filters.py
│   │   ├── urls.py
│   │   └── tests/
│   └── applications/       # Job applications, status workflow
│       ├── models.py
│       ├── serializers.py
│       ├── views.py
│       ├── tasks.py        # Celery async tasks
│       ├── urls.py
│       └── tests/
├── docker/
│   ├── Dockerfile
│   └── entrypoint.sh
├── docker-compose.yml
├── requirements/
│   ├── base.txt
│   ├── development.txt
│   └── production.txt
├── manage.py
├── pytest.ini
├── .env.example
├── .gitignore
└── README.md
```

## Quick Start

### With Docker (recommended)

```bash
git clone https://github.com/amanda-dandure/jobboard-api.git
cd jobboard-api
cp .env.example .env
docker compose up --build
```

The API will be available at `http://localhost:8000/api/v1/`

Swagger docs at `http://localhost:8000/api/docs/`

### Without Docker

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements/development.txt
cp .env.example .env

# Start PostgreSQL and Redis locally, then:
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

In a separate terminal:
```bash
celery -A config worker -l info
```

## API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/register/` | Register (employer or job seeker) |
| POST | `/api/v1/auth/login/` | Obtain JWT token pair |
| POST | `/api/v1/auth/refresh/` | Refresh access token |
| GET | `/api/v1/auth/me/` | Current user profile |

### Jobs
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/jobs/` | List jobs (filtered, paginated) |
| POST | `/api/v1/jobs/` | Create job (employer only) |
| GET | `/api/v1/jobs/{id}/` | Job detail |
| PUT | `/api/v1/jobs/{id}/` | Update job (owner only) |
| DELETE | `/api/v1/jobs/{id}/` | Delete job (owner only) |
| GET | `/api/v1/jobs/search/?q=python` | Full-text search |

### Applications
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/jobs/{id}/apply/` | Apply to job (seeker only) |
| GET | `/api/v1/applications/` | My applications (seeker) / Received (employer) |
| PATCH | `/api/v1/applications/{id}/status/` | Update status (employer only) |

### Filters & Pagination

```
GET /api/v1/jobs/?category=engineering&location=johannesburg&min_salary=30000&experience=mid
GET /api/v1/jobs/?cursor=cD0yMDI1LTA1LTIy
```

## Running Tests

```bash
# With Docker
docker compose exec web pytest -v

# Without Docker
pytest -v
```

## Environment Variables

See `.env.example` for all required variables.

## Roadmap

- [ ] Email verification on registration
- [ ] Saved jobs / bookmarks
- [ ] Employer company profiles
- [ ] CV parsing with AI
- [ ] WebSocket notifications for real-time status updates

## License

MIT
