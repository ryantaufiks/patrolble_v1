# PatrolBLE - Step 1 (Web)

Modern Django + Tailwind (CDN) app for managing security patrols.

## Features (Step 1)
- Auth: login/logout, roles via Groups (Admin, Manager, Security Officer)
- Models: Site, PatrolRoute, Checkpoint, PatrolLog
- Admin + simple CRUD pages (Sites, Routes, Checkpoints)
- Officer dashboard and BLE scan placeholder (Web Bluetooth)
- Reports: CSV and PDF exports

## Quickstart
```bash
# Windows PowerShell (from project root)
py -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py seed_initial --superuser admin --superpass admin123 --password password123
.\.venv\Scripts\python manage.py runserver 0.0.0.0:8000
```

Open http://localhost:8000
- Admin: http://localhost:8000/admin/
- Login: http://localhost:8000/accounts/login/
- Officer: http://localhost:8000/patrol/officer/
- Reports: http://localhost:8000/reports/logs.csv and /reports/logs.pdf

Default users created by seeder:
- Superuser: admin / admin123
- Manager: manager / password123
- Officer: officer / password123

## Notes
- Web Bluetooth requires HTTPS and browser support; scanning page is a placeholder.
- For production, update `ALLOWED_HOSTS` and configure static files.
