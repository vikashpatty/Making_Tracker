# Coupon & Deal Tracker

A lightweight web app to track coupons, promo codes, and deals so you can avoid missing expirations and keep your best savings options in one place.

## Features
- Add/edit/delete coupons.
- Fields for store, code, description, expiry date, and discount value.
- Status badges: **Active**, **Expiring Soon**, **Expired**.
- Search and filter by store/status.
- Sort by expiry date and savings value.
- Local persistence with SQLite.
- CSV export for backup.

## Tech stack
- Python 3.11+
- Flask
- SQLite (via SQLAlchemy)
- Bootstrap 5

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app.py run --debug
```

Then open `http://127.0.0.1:5000`.

## Project layout
- `app.py`: Flask app + routes.
- `models.py`: database model.
- `templates/`: HTML templates.
- `static/`: styles.
- `DEPLOYMENT.md`: deployment research and step-by-step guides.

## Environment variables
- `SECRET_KEY`: Flask secret key.
- `DATABASE_URL`: SQLAlchemy DB URL. Defaults to `sqlite:///coupons.db`.

## Notes
This project was created from the shared conversation context around coupon hunting tips and practical tracking.
