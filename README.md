# Aniket Kumar — Portfolio

A responsive, single-page portfolio for Aniket Kumar, focused on Cloud, DevOps, DevSecOps, and AI/ML engineering. The original HTML and CSS design stays in place; the profile and project cards can now load from APIs, and contact form submissions are saved in PostgreSQL before the existing email-compose action runs.

## Project structure

```text
portfolio-website/
├── backend/
│   ├── common.py                 # Shared FastAPI setup and CORS
│   ├── database.py               # PostgreSQL connection, tables, and starter content
│   ├── requirements.txt
│   └── services/
│       ├── profile/main.py       # Profile API
│       ├── projects/main.py      # Projects API
│       ├── contact/main.py       # Contact form API
│       └── health/main.py        # API/database health check
├── app.js
├── index.html
├── style.css
└── aniketphoto.png
```

The four services run as separate FastAPI applications and use one local PostgreSQL database. The database tables and starter profile/project rows are created automatically when a service starts. Existing portfolio content remains visible if the profile or projects APIs are unavailable.

## Requirements

- Python 3.10 or newer
- PostgreSQL
- A modern browser

## Run locally

### 1. Create the database

Start PostgreSQL, then create the portfolio database once:

```powershell
psql -U postgres -c "CREATE DATABASE portfolio_db;"
```

The default connection is `postgresql://postgres:postgres@localhost:5432/portfolio_db`. If your PostgreSQL username, password, host, or port differs, set `DATABASE_URL` in each backend terminal before starting that service. For example:

```powershell
$env:DATABASE_URL = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/portfolio_db"
```

### 2. Install the backend dependencies

From the `portfolio-website` directory:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

### 3. Start the four services

Open four PowerShell terminals in the `portfolio-website` directory. Set `DATABASE_URL` in each terminal if you are not using the default connection, then run one command per terminal:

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

Each service has interactive API documentation at `/docs` on its port. The health endpoint is `http://localhost:8004/health`.

### 4. Serve the website

Open another terminal in the `portfolio-website` directory:

```powershell
py -m http.server 5500
```

Visit `http://localhost:5500`. Serving the site over HTTP allows the browser to call the local APIs. If an API is unavailable, the original profile and project content stays on screen; the contact form still opens the prefilled email as a fallback.

## API routes

| Service | Route | Purpose |
| --- | --- | --- |
| Profile | `GET http://localhost:8001/api/profile` | Read profile name, role, location, and summary |
| Projects | `GET http://localhost:8002/api/projects` | Read the portfolio project cards |
| Contact | `POST http://localhost:8003/api/contact` | Validate and save a contact message |
| Health | `GET http://localhost:8004/health` | Check API and PostgreSQL connectivity |

## Existing features

- Responsive single-page layout, navigation, and project links.
- Accessible light/dark theme toggle with saved preference.
- Scroll-to-section navigation, reveal animations, and back-to-top button.
- Contact form validates fields, saves the message when the Contact service is available, and opens a prefilled email for the existing email-compose flow.
