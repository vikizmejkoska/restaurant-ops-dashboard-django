# Restaurant Ops Dashboard

A Django-based internal operations dashboard for managing restaurants, menus, orders, support tickets, and analytics.

## Tech Stack

Python, Django, Django REST Framework, PostgreSQL/SQLite, Django Templates, Bootstrap 5

## Features

- Restaurant and menu management
- Order status workflow
- Support ticket management
- Analytics dashboard
- Role-based access control
- REST API endpoints
- Demo seed data
- Tests

## Demo Users

admin_user / admin12345  
manager_user / manager12345  
support_user / support12345

## Setup

1. Create and activate a virtual environment:

Windows:

    python -m venv .venv
    .venv\Scripts\activate

2. Install dependencies:

    pip install -r requirements.txt

3. Run migrations:

    python manage.py migrate

4. Seed demo data:

    python manage.py seed_demo_data

5. Run the server:

    python manage.py runserver

Open:

    http://127.0.0.1:8000/

## Useful URLs

- /dashboard/
- /restaurants/
- /menu-items/
- /orders/
- /tickets/
- /api/docs/
- /admin/

## API Endpoints

- /api/restaurants/
- /api/menu-items/
- /api/orders/
- /api/orders/<id>/status/
- /api/tickets/
- /api/tickets/<id>/status/
- /api/analytics/dashboard/

## Tests

    python manage.py test

## Notes

- PostgreSQL can be configured through environment variables.
- SQLite can be used as a local fallback.
- .env and local database files are ignored by Git.