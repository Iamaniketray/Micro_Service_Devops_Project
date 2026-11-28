# Aniket Kumar Portfolio

A responsive portfolio website backed by four small FastAPI services and a shared PostgreSQL database. The site keeps its saved profile and project content visible if the corresponding APIs are unavailable. Contact submissions are saved to PostgreSQL before the existing email-compose flow opens.

## Project structure

```text
portfolio-website/
|-- backend/
|   |-- services/
|   |   |-- contact/main.py
|   |   |-- health/main.py
|   |   |-- profile/main.py
|   |   `-- projects/main.py
|   |-- common.py
|   |-- database.py
|   `-- requirements.txt
|-- tests/
|   |-- test_api.py
|   |-- test_frontend_config.py
|   `-- frontend.test.js
|-- .env.example
|-- app.js
|-- configure_frontend.py
|-- index.html
|-- style.css
`-- aniketphoto.png
```

## Requirements

- Python 3.10 or newer
- PostgreSQL
- Node.js 18 or newer to run the frontend tests
- A modern browser

## Local setup

Run these commands from the `portfolio-website` directory in PowerShell.

### 1. Create a virtual environment and install dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

### 2. Configure PostgreSQL

Create a PostgreSQL database named `portfolio_db`:

```powershell
psql -U postgres -c "CREATE DATABASE portfolio_db;"
```

Then copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and set `DATABASE_URL` to your PostgreSQL connection string. For example:

```text
DATABASE_URL=postgresql://your_user:your_password@localhost:5432/portfolio_db
```

Set `PROFILE_API_URL`, `PROJECTS_API_URL`, and `CONTACT_API_URL` in the same file to the URLs where each API service will run. The example file contains the local development URLs. Generate the frontend's runtime configuration after editing `.env`:

```powershell
.\.venv\Scripts\python.exe configure_frontend.py
```

This creates `api-config.js`, which is ignored by Git. Run the generator again whenever the API URLs change.

The backend loads `.env` automatically. Environment variables already set by the shell take precedence. Keep `.env` private; it is excluded by `.gitignore`.

The services create their tables and insert starter profile and project rows when they start. Existing rows are not overwritten.

### 3. Start the services

Open four PowerShell terminals in the project directory and run one command in each:

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.services.profile.main:app --reload --port 8001
```

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.services.projects.main:app --reload --port 8002
```

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.services.contact.main:app --reload --port 8003
```

```powershell
.\.venv\Scripts\python.exe -m uvicorn backend.services.health.main:app --reload --port 8004
```

Each service provides interactive documentation at `/docs`. The health endpoint is `http://localhost:8004/health`.

### 4. Serve the website

In another terminal, run:

```powershell
python -m http.server 5500
```

Open `http://localhost:5500` in a browser. The frontend API URLs come from `PROFILE_API_URL`, `PROJECTS_API_URL`, and `CONTACT_API_URL` in the generated configuration.

## API routes

| Service | Method and route | Purpose |
| --- | --- | --- |
| Profile | `GET /api/profile` | Read the portfolio profile |
| Projects | `GET /api/projects` | Read project cards |
| Contact | `POST /api/contact` | Validate and save a contact message |
| Health | `GET /health` | Check API and PostgreSQL connectivity |

## Run automated tests

The tests use mocked database connections, so PostgreSQL does not need to be running:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
node --test tests\frontend.test.js
```

## Existing features

- Responsive single-page layout with navigation and project links.
- Light/dark theme toggle with saved preference.
- Scroll-to-section navigation, reveal animations, and a back-to-top button.
- Contact form validation, database persistence, and prefilled email fallback.
