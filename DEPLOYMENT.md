# Deployment Guide (Researched)

This document summarizes practical deployment options for the Flask Coupon Tracker and provides step-by-step instructions.

## 1) Render (recommended quick start)

Why: simple Git-based deploys, free/low-cost tiers, managed HTTPS.

### Steps
1. Push this repo to GitHub.
2. In Render, create a **Web Service** from the repo.
3. Configure:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`
4. Add environment variables:
   - `SECRET_KEY`: long random value
   - `DATABASE_URL`: optional (if omitted, local SQLite file is used)
5. Deploy.

### Notes
- For production durability, prefer Postgres over local SQLite.
- If using Postgres, set `DATABASE_URL` to the provided connection string.

## 2) Railway

Why: easy full-stack hosting with managed Postgres.

### Steps
1. Create a new Railway project from GitHub.
2. Add a Postgres service and copy its `DATABASE_URL`.
3. Add env vars in the app service:
   - `DATABASE_URL`
   - `SECRET_KEY`
4. Set start command to `gunicorn app:app`.
5. Deploy and open the generated domain.

## 3) Docker + any VPS/container platform

Why: portable and production-like.

### Dockerfile
Create this file:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV PORT=8000
CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:app"]
```

Build and run:

```bash
docker build -t coupon-tracker .
docker run -p 8000:8000 -e SECRET_KEY=change-me coupon-tracker
```

## Production checklist
- Use a managed Postgres database.
- Set a strong `SECRET_KEY`.
- Add backups for the database.
- Enable app monitoring/logging.
- Keep dependencies updated.
- Add basic auth/account layer if multiple users will access the app.

## Sources consulted
- Flask deployment docs: https://flask.palletsprojects.com/en/stable/deploying/
- Gunicorn docs: https://docs.gunicorn.org/en/stable/run.html
- Render Flask deploy guide: https://render.com/docs/deploy-flask
- Railway deployment docs: https://docs.railway.com/guides
