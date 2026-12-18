<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Flask-3.1-000000?style=for-the-badge&logo=flask&logoColor=white"/>
  <img src="https://img.shields.io/badge/HTMX-2.0-3366CC?style=for-the-badge&logo=htmx&logoColor=white"/>
  <img src="https://img.shields.io/badge/Celery-5.5-37814A?style=for-the-badge&logo=celery&logoColor=white"/>
  <img src="https://img.shields.io/badge/OpenAI-2.37-412991?style=for-the-badge&logo=openai&logoColor=white"/>
  <img src="https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white"/>
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
  <br/>
  <img src="https://img.shields.io/badge/tests-19%20passing-brightgreen?style=flat-square"/>
  <img src="https://img.shields.io/badge/coverage-66%25-yellow?style=flat-square"/>
</p>

<h1 align="center">AI Task Manager</h1>

<p align="center">
  A task manager built with <strong>Flask 3</strong>, <strong>HTMX</strong> and <strong>OpenAI</strong>: keep tasks in one organization, see them on a dashboard, export them as a PDF, and fill in a task from a plain-English sentence.
  <br/><br/>
  <a href="#features">Features</a> •
  <a href="#quick-start">Quick Start</a> •
  <a href="#docker-deployment">Docker</a> •
  <a href="#testing">Testing</a> •
  <a href="#project-structure">Structure</a>
</p>

---

## Status

**Live demo:** https://ai-task-manager-mohammedrafeeqai50-1094.vercel.app - running on Vercel with a Neon Postgres database. The database starts empty, so register an account to try it.

**What is real:** registration and login, one organization per account, task create/edit/delete, dashboard counts with two Chart.js doughnuts, and an A4 PDF export. That whole path runs from a clean checkout and is covered by the 19 tests in `tests/`.

**The AI features need an API key.** The plain-English task box and the AI chat call OpenAI, so without `OPENAI_API_KEY` they show an inline notice instead of running. The rest of the app works normally without a key, and the public demo runs without one, which is why both surfaces show that notice there.

**What is thin or missing:** the chat model sees your message only, never your tasks; task comments and labels exist as tables with no routes or UI; there are no organization members, invites or role checks; the Celery worker writes a weekly report row that nothing displays, and the demo deployment runs with `CELERY_ENABLED=false`, so that job is absent there; there is no migration history, no password reset, no pagination and no rate limiting.

---

## Features

| Capability | What it actually does |
|---|---|
| **Plain-English task entry** | The new-task form has a "describe it in plain English" box that calls `POST /ai/parse` (OpenAI `gpt-4o`, JSON mode) and fills title, description, priority and due date. Needs a working `OPENAI_API_KEY`. |
| **Priority suggestion** | `POST /ai/suggest-priority` returns a priority, a due date and a one-line reason from `gpt-4o-mini`. Endpoint only: nothing in the UI calls it. |
| **AI chat** | `GET /ai/chat` posts your message to `gpt-4o` and streams the reply into the page. The model gets your message and a fixed system prompt, not your task data. |
| **Weekly report job** | A Celery beat task counts tasks per organization, asks `gpt-4o` for a summary and stores it in the `ai_interaction` table. Nothing in the app reads it back. Runs only when `CELERY_ENABLED=true`. |
| **Auth** | Register, login and logout with Flask-Login and Werkzeug password hashing. No reset or email verification. |
| **Organizations** | One organization per account, created right after registration; every task query is scoped to it. No members, no invites, no role checks. |
| **Tasks** | Create, edit, view and delete tasks with status, priority and due date, in a list with status and priority badges. |
| **Dashboard** | Counts by status and priority, drawn as two Chart.js doughnuts. |
| **PDF export** | Server-side A4 report of the organization's tasks with xhtml2pdf. |
| **Docker** | `docker-compose.yml` describes web, worker, beat, PostgreSQL 16 and Redis 7. |

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Runtime** | Python 3.13.13 |
| **Web Framework** | Flask 3.1.3 |
| **Frontend** | Jinja2 + HTMX 2.0.4 + Bootstrap 5.3.3 |
| **ORM** | Flask-SQLAlchemy 3.1.1 |
| **Migrations** | Flask-Migrate (Alembic) |
| **Auth** | Flask-Login 0.6.3 |
| **Forms** | Flask-WTF + WTForms |
| **AI** | OpenAI 2.37.0 |
| **Async Queue** | Celery 5.5.1 + Redis |
| **PDF** | xhtml2pdf 0.2.17 |
| **Charts** | Chart.js 4.4.7 |
| **Database** | SQLite (dev) / PostgreSQL 16 (prod) |
| **Container** | Docker + docker-compose |
| **WSGI** | gunicorn 23.0.0 |

---

## Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/mohammedrafeeq-dev/ai-task-manager.git
cd ai-task-manager
python -m venv venv
# Windows: venv\Scripts\activate  |  macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and set at minimum:
- `SECRET_KEY` — a random secret string
- `OPENAI_API_KEY` — your OpenAI API key (AI features require this)

### 3. Run

```bash
flask run
```

Open **http://localhost:5000**, register an account and create an organization. Tables are created on first start by `db.create_all()`, so there is no migration step to run.

The app boots and works without an OpenAI key: the plain-English box and the AI chat show an inline notice, and the `/ai/*` endpoints return HTTP 503. With a key that OpenAI rejects (the placeholder from `.env.example`), they return HTTP 500.

---

## Docker Deployment

Run the entire stack (web + worker + beat + PostgreSQL + Redis) with a single command:

```bash
docker-compose up --build
```

| Service | Role |
|---|---|
| `web` | Flask app behind gunicorn on port 5000 |
| `worker` | Celery worker consuming AI tasks |
| `beat` | Celery beat scheduling weekly reports |
| `db` | PostgreSQL 16 (persistent volume) |
| `redis` | Redis 7 message broker |

---

## Testing

```bash
# Run all tests
pytest

# With coverage report
pytest --cov=app --cov=core --cov=features --cov-report=html

# Open the HTML report
# Windows: start htmlcov/index.html
# macOS:   open htmlcov/index.html
```

**19 tests** pass, covering auth, organizations, tasks, dashboard and PDF export. Line coverage measured with the command above is **66%**; the AI services and the Celery task are the untested parts, and `tests/conftest.py` builds its own app instead of calling `create_app()`.

---

## Project Structure

```
ai-task-manager/
├── app.py                  Flask application factory
├── celery_app.py           Celery app + beat schedule
├── config.py               Configuration classes
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
│
├── core/                   Application kernel
│   ├── database.py         SQLAlchemy instance
│   ├── extensions.py       Flask extension initialisation
│   ├── logging.py          Async non-blocking logger
│   ├── middleware.py       Request ID middleware
│   └── models/
│       └── mixins.py       PKMixin, TimestampMixin, OrganizationMixin
│
├── features/               Domain-driven modules
│   ├── auth/               Registration, login, logout
│   ├── organizations/      Multi-tenant org management
│   ├── tasks/              Full CRUD, comments, labels, PDF export
│   ├── ai/                 NLP parse, smart priority, chat, reports
│   └── dashboard/          Stats aggregation + Chart.js
│
├── templates/              Jinja2 templates
│   ├── base.html           Bootstrap 5 layout with nav
│   ├── auth/               Login & register pages
│   ├── organizations/      Create & settings pages
│   ├── tasks/              List, detail, form, PDF report
│   ├── dashboard/          Dashboard with Chart.js
│   └── ai/                 Chat interface
│
├── static/                 Static assets
│   ├── css/app.css         Custom styles
│   └── js/app.js           HTMX helpers & Chart.js
│
├── tests/                  19 passing tests
└── PROJECT_MAP.md          Full architecture reference
```

---

## API Endpoints

| Route | Method | Description |
|---|---|---|
| `/health` | GET | Health check |
| `/auth/login` | GET/POST | User login |
| `/auth/register` | GET/POST | User registration |
| `/auth/logout` | GET | Logout |
| `/org/create` | GET/POST | Create organization |
| `/org/settings` | GET/POST | Organization settings |
| `/tasks` | GET | Task list |
| `/tasks/new` | GET/POST | Create task |
| `/tasks/<id>` | GET | Task detail |
| `/tasks/<id>/edit` | GET/POST | Edit task |
| `/tasks/<id>/delete` | POST | Delete task |
| `/tasks/export/pdf` | GET | Export PDF report |
| `/dashboard` | GET | Dashboard with stats & charts |
| `/ai/parse` | POST | NLP task parsing |
| `/ai/suggest-priority` | POST | Priority suggestion |
| `/ai/chat` | GET/POST | AI chat assistant |

---

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `SECRET_KEY` | **Yes** | `dev-secret-key` | Flask session secret |
| `DATABASE_URL` | No | `sqlite:///data.db` | Database connection URI |
| `REDIS_URL` | No | `redis://localhost:6379/0` | Redis broker URL |
| `OPENAI_API_KEY` | AI features | `""` | OpenAI API key |
| `FLASK_ENV` | No | `development` | `development` or `production` |
| `CELERY_ENABLED` | Celery | `false` | Set to `true` to build the Celery app, register the weekly task and load the beat schedule |

---

## License

MIT. See [LICENSE](LICENSE).

---

<p align="center">
  Built with ❤️ using Flask, HTMX, and OpenAI
</p>
