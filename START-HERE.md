# START HERE

1. Install Python, Node.js and PostgreSQL.
2. Open Terminal 1:
   - `cd backend`
   - create/activate `.venv`
   - `pip install -r server/requirements.txt`
   - create `.env` from `.env.example`
   - configure `DATABASE_URL`
   - `cd server`
   - `flask db upgrade`
   - `python app.py`
3. Open Terminal 2:
   - `cd frontend`
   - `npm install`
   - `npm run dev`
4. Open the Vite URL shown in Terminal 2, normally `http://localhost:5173`.
5. API health check: `http://localhost:5555/api/health`.

For full setup, troubleshooting and deployment notes, read `README.md` and `DEPLOYMENT.md`.
