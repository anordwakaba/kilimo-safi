# Kilimo Rada — Complete Full-Stack Project

This package combines the supplied **Kilimo-Rada backend** and **Kilimorada frontend** into one runnable project.

## Project structure

```text
kilimo-rada-complete/
├── backend/
│   ├── server/          # Flask API, models, routes, migrations and tests
│   └── docs/            # project documentation / ERD
├── frontend/            # React + Vite application
├── .gitignore
└── README.md
```

## Requirements

Install these first:

- Python 3.10+ (3.11 recommended)
- Node.js 20+ recommended
- npm
- PostgreSQL 14+ for a local database
- Git

## 1. Run the backend

Open a terminal in the project root.

### Create a virtual environment

**Windows PowerShell**

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux / Git Bash**

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
```

### Install Python packages

```bash
pip install -r server/requirements.txt
```

### Configure environment variables

Copy the example file to `.env`:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Set a real `SECRET_KEY` and your PostgreSQL `DATABASE_URL`.

### Start PostgreSQL

Create a database, for example:

```text
kilimo_rada
```

Then set:

```text
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/kilimo_rada
```

### Run migrations

From `backend/`:

```bash
cd server
flask db upgrade
```

If your Flask environment does not automatically find the application, set the Flask app explicitly before the command:

```bash
export FLASK_APP=app.py
flask db upgrade
```

Windows PowerShell:

```powershell
$env:FLASK_APP="app.py"
flask db upgrade
```

### Start the API

From `backend/server`:

```bash
python app.py
```

The API is configured by the supplied project to run on port **5555**.

Health check:

```text
http://localhost:5555/api/health
```

## 2. Run the frontend

Open a second terminal.

```bash
cd frontend
npm install
npm run dev
```

The Vite development server normally opens at:

```text
http://localhost:5173
```

The supplied Vite configuration proxies `/api` requests to the Flask backend at:

```text
http://localhost:5555
```

Therefore, run both servers at the same time:

```text
Terminal 1 → Flask API → http://localhost:5555
Terminal 2 → React/Vite → http://localhost:5173
```

## 3. Production frontend build

From `frontend/`:

```bash
npm run build
```

The production files are generated in `frontend/dist/`.

To preview the production build locally:

```bash
npm run preview
```

## 4. Backend tests

From `backend/`:

```bash
cd server
pytest
```

## 5. Database seed

The backend contains `server/seed.py`. Review its expected environment and database state before running it in a production database.

## 6. Main backend areas

- `server/app.py` — Flask application entry point
- `server/config.py` — configuration
- `server/models.py` — database models
- `server/routes/` — API route modules
- `server/schemas/` — request/response schemas
- `server/services.py` — service/business logic
- `server/migrations/` — Alembic/Flask-Migrate migrations
- `server/tests/` — backend tests

## 7. Main frontend areas

- `src/App.jsx` — application shell/routes
- `src/api/` — API clients
- `src/context/` — authentication/application context
- `src/layouts/` — application layouts
- `src/pages/` — application pages
- `src/components/` — reusable UI components
- `src/utils/` — frontend utilities

## 8. Common troubleshooting

### API connection error

Make sure Flask is running on port 5555 before starting the frontend.

### PostgreSQL connection error

Check:

1. PostgreSQL is running.
2. The database exists.
3. `DATABASE_URL` is correct.
4. The Python virtual environment is active.
5. Required packages from `server/requirements.txt` were installed.

### CORS / proxy problems

During local development, use the supplied Vite proxy and call API paths beginning with `/api` from the frontend.

### Node dependency problems

Try:

```bash
rm -rf node_modules
npm ci
npm run build
```

On Windows PowerShell:

```powershell
Remove-Item -Recurse -Force node_modules
npm ci
npm run build
```

## 9. Important production notes

Do not commit `.env` files, database passwords, API keys, JWT/secret keys, Cloudinary credentials, or Africa's Talking credentials.

For production, use managed PostgreSQL and configure environment variables in the hosting provider rather than committing secrets.

The backend can be served with Gunicorn using the dependency already listed in `requirements.txt`, for example:

```bash
gunicorn -b 0.0.0.0:5555 app:app
```

The exact production environment variables and database migration command should be configured in the selected hosting provider.
