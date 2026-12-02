# Deployment checklist

## Backend

Recommended production setup:

- Python web service
- Gunicorn start command:
  `cd server && gunicorn -b 0.0.0.0:$PORT app:app`
- PostgreSQL database
- Set `SECRET_KEY` and `DATABASE_URL` as secrets
- Run database migrations before serving traffic

## Frontend

Recommended production setup:

- Vite/React static build
- Build command: `npm run build`
- Output directory: `dist`

The frontend's API URL must point to the deployed backend in production. If the frontend is configured to use `/api`, configure the hosting platform or reverse proxy to route `/api` to the Flask service.
