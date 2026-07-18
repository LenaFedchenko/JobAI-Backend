# JobAI Backend

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-async-009688?logo=fastapi&logoColor=white">
  <img alt="JWT" src="https://img.shields.io/badge/JWT-RS256-000000?logo=jsonwebtokens&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-asyncpg-4169E1?logo=postgresql&logoColor=white">
  <img alt="SQLAlchemy" src="https://img.shields.io/badge/SQLAlchemy-2.0-D71F00">
  <img alt="Alembic" src="https://img.shields.io/badge/Alembic-migrations-6A5ACD">
</p>

JobAI is an async FastAPI backend for managing a job search workflow: users can store resumes, save vacancies, track applications, and run a resume-to-vacancy fit analysis that returns a match score, missing skills, recommendations, and a draft cover letter.

Authentication is a first-class part of the system: JobAI uses JWT bearer access tokens signed with **RS256** private/public keys, bcrypt password hashing, and protected FastAPI dependencies to make sure each user can access only their own resumes, vacancies, applications, and analyses.

The project is built as a portfolio-ready backend service with a modular domain structure, PostgreSQL persistence, Alembic migrations, JWT-based authorization, request validation, and per-user data ownership checks.

## Why This Project Matters

Job search products are data-heavy and workflow-driven. JobAI focuses on the backend pieces that matter in that domain:

- authenticated user accounts;
- private resume and vacancy management;
- application tracking across selected resumes and vacancies;
- deterministic resume-vacancy matching without relying on external AI APIs;
- clean separation between API handlers, use cases, repositories, schemas, and database models.

## Core Features

| Area | What it does |
| --- | --- |
| Authentication | Register, log in, and resolve the current user with bearer JWT tokens. |
| Resume management | Create, read, update, and delete resumes owned by the authenticated user. |
| Vacancy management | Store job postings with company, salary, location, work format, description, and requirements. |
| Applications | Connect a resume to a vacancy, track status, and keep private notes. |
| Fit analysis | Compare resume content and vacancy requirements, then produce a score, missing skills, recommendations, and a cover letter draft. |
| Authorization | Protect user-owned resources and reject cross-user access at the use-case layer. |
| Database migrations | Version database schema changes with Alembic. |

## Architecture

```mermaid
flowchart LR
    Client[Client / Swagger UI] --> API[FastAPI routers]
    API --> UseCases[Use cases]
    UseCases --> Repositories[Repositories]
    Repositories --> DB[(PostgreSQL)]
    UseCases --> Analysis[Resume-vacancy analysis service]
    API --> Auth[JWT auth dependency]
    Auth --> DB
```

The codebase follows a simple module-per-domain layout. Each feature area keeps its HTTP routes, Pydantic schemas, business rules, repository functions, and SQLAlchemy models close together.

```text
src/
  core/
    config.py       # Pydantic settings
    db.py           # async SQLAlchemy engine and sessions
    base.py         # shared SQLAlchemy base model
  modules/
    auth/           # registration, login, JWT, password hashing
    resumes/        # resume CRUD
    vacancies/      # vacancy CRUD
    applications/   # application tracking
    analyses/       # resume-vacancy matching workflow
  main.py           # FastAPI application entrypoint
alembic/
  versions/         # database migrations
```

## Domain Model

```mermaid
erDiagram
    USERS ||--o{ RESUMES : owns
    USERS ||--o{ VACANCIES : owns
    USERS ||--o{ APPLICATIONS : tracks
    USERS ||--o{ ANALYSES : runs
    RESUMES ||--o{ APPLICATIONS : used_for
    VACANCIES ||--o{ APPLICATIONS : targets
    RESUMES ||--o{ ANALYSES : compared_in
    VACANCIES ||--o{ ANALYSES : compared_in
```

## Tech Stack

- **FastAPI** for API routing, dependency injection, validation, and OpenAPI docs.
- **SQLAlchemy 2.0 async ORM** for database models and queries.
- **PostgreSQL** with **asyncpg** as the async driver.
- **Alembic** for schema migrations.
- **Pydantic v2** and **pydantic-settings** for request schemas and configuration.
- **PyJWT** with **RS256** private/public key signing.
- **bcrypt** for password hashing.
- **Docker Compose** for local PostgreSQL and database UI services.

## API Overview

All business resources require `Authorization: Bearer <access_token>`.

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Health check message. |
| `POST` | `/auth/register` | Create a new user. |
| `POST` | `/auth/login` | Authenticate and return a JWT access token. |
| `GET` | `/auth/me` | Return the current authenticated user. |
| `POST` | `/resumes/` | Create a resume. |
| `GET` | `/resumes/` | List current user's resumes. |
| `GET` | `/resumes/{resume_id}` | Read one resume. |
| `PUT` | `/resumes/{resume_id}` | Update one resume. |
| `DELETE` | `/resumes/{resume_id}` | Delete one resume. |
| `POST` | `/vacancies` | Create a vacancy. |
| `GET` | `/vacancies` | List current user's vacancies. |
| `GET` | `/vacancies/{id_vac}` | Read one vacancy. |
| `PUT` | `/vacancies/{id_vac}` | Update one vacancy. |
| `DELETE` | `/vacancies/{id_vac}` | Delete one vacancy. |
| `POST` | `/applications/` | Create an application from a resume and vacancy. |
| `GET` | `/applications/` | List current user's applications. |
| `GET` | `/applications/{app_id}` | Read one application. |
| `PUT` | `/applications/{application_id}` | Update status or notes. |
| `DELETE` | `/applications/{application_id}` | Delete one application. |
| `POST` | `/analyses` | Run resume-vacancy analysis. |
| `GET` | `/analyses` | List current user's analyses. |
| `GET` | `/analyses/{id_analysis}` | Read one analysis result. |
| `DELETE` | `/analyses/{id_analysis}` | Delete one analysis. |

Interactive API documentation is available at:

- Swagger UI: `http://localhost:8080/docs`
- ReDoc: `http://localhost:8080/redoc`

## Getting Started

### Prerequisites

- Python 3.10+
- Docker and Docker Compose
- OpenSSL

### 1. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start PostgreSQL

```bash
docker compose up -d pg
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
APP_CONFIG__DB__URL=postgresql+asyncpg://<user>:<password>@localhost:5432/jobs
APP_CONFIG__DB__ECHO=false
APP_CONFIG__DB__ECHO_POOL=false
APP_CONFIG__DB__POOL_SIZE=10
APP_CONFIG__DB__MAX_OVERFLOW=50
APP_CONFIG__RUN__HOST=0.0.0.0
APP_CONFIG__RUN__PORT=8080
```

Use the local database credentials from your `docker-compose.yml`, or replace them with your own.

### 5. Generate JWT keys

```bash
openssl genrsa -out jwt-private.pem 2048
openssl rsa -in jwt-private.pem -outform PEM -pubout -out jwt-public.pem
```

### 6. Apply database migrations

```bash
python -m alembic upgrade head
```

### 7. Run the API

```bash
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8080
```

Then open `http://localhost:8080/docs`.

## Example Workflow

1. Register a user with `POST /auth/register`.
2. Log in with `POST /auth/login` and copy the returned bearer token.
3. Authorize in Swagger UI.
4. Create a resume with `POST /resumes/`.
5. Create a vacancy with `POST /vacancies`.
6. Create an application with `POST /applications/`.
7. Run matching with `POST /analyses`.
8. Review the score, missing skills, recommendations, and generated cover letter.

## Security And Data Ownership

- Passwords are hashed with bcrypt before storage.
- JWT access tokens are signed with an RSA private key and verified with the matching public key.
- Authenticated routes resolve the current user through a FastAPI dependency.
- User-owned resources are checked before read, update, delete, application creation, and analysis creation.
- Local secrets are excluded from git through `.gitignore`.

## Current Scope

The matching engine is intentionally deterministic: it compares resume skills and text against vacancy requirements and description using local string similarity logic. This keeps the project easy to run, test, and review without external API keys.

## Roadmap

- Add automated tests for auth flows, ownership checks, and CRUD behavior.
- Add pagination and filtering for long resume, vacancy, application, and analysis lists.
- Replace free-form status strings with enums.
- Improve analysis quality with structured skill parsing.
- Add OpenAPI examples for faster manual QA.
