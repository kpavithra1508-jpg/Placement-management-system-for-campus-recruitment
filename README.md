# Enterprise AI-Powered Placement Management System

Apex Placement AI is a production-ready, enterprise-grade Placement Management System built with a Clean Architecture, suited for large university cohorts and enterprise recruitment.

## Technology Stack

- **Frontend**: Next.js 15 (App Router) + TypeScript + Tailwind CSS + Framer Motion + Lucide Icons
- **Backend**: FastAPI (Python) + SQLAlchemy 2.0 (Async Engine) + Pydantic v2
- **Database**: PostgreSQL (30 normalized tables, primary keys, indexing, cascade delete rules)
- **Broker & Queue**: Redis + Celery (for parsing resumes and dispatching notifications asynchronously)
- **Web Server & Proxy**: Nginx (reverse-proxy routing for frontend `/` and API `/api/v1`)
- **Deployment**: Docker & Multi-stage docker-compose orchestrations

---

## Architectural Breakdown

The backend follows **Clean Architecture & Repository Pattern**:
1. **Domain Models** (`backend/app/models/`): Houses the database models (30 tables).
2. **Repository Layer** (`backend/app/repositories/`): Data retrieval/mutation abstraction layer.
3. **Service Layer** (`backend/app/services/`): Decoupled business logic (AI parser, predictive ML algorithms, offer generator).
4. **Controllers / API Route Handlers** (`backend/app/api/`): HTTP routers with JWT validation and strict Role-Based Access Controls (Student, Officer, HR, Admin).

---

## Local Setup

### Prerequisite
Ensure Docker & Docker Compose are installed.

### Steps
1. Clone the project and navigate into the root directory.
2. Copy `.env.example` to `.env` and fill in your local values:
   ```bash
   cp .env.example .env
   ```
3. Spin up the entire environment:
   ```bash
   docker compose up --build
   ```
4. Once running, open:
   - **Main UI Dashboard**: `http://localhost`
   - **Interactive API Documentation (Swagger)**: `http://localhost:8000/docs`
   - **ReDoc documentation**: `http://localhost:8000/redoc`

---

## Test Accounts (Seed Data)
Demo account passwords are loaded from your local `.env` file (see `.env.example`):
- **Student**: `student@university.edu` (`DEMO_STUDENT_PASSWORD`)
- **Placement Officer**: `officer@placement.com` (`DEMO_OFFICER_PASSWORD`)
- **Company HR**: `hr@google.com` (`DEMO_HR_PASSWORD`)
- **Super Admin**: `admin@placement.com` (`DEMO_ADMIN_PASSWORD`)
