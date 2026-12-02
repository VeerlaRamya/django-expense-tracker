# Expense Tracker (Django)

A multi-user web app to record and review daily expenses. Each user signs up, logs in and manages only their own data.

## Features
- User registration, login and logout (Django authentication)
- Create, read, update and delete expenses (CRUD)
- Filter by category, total spent and per-category summary
- Users cannot view or edit each other's expenses
- Form validation (amount must be greater than zero)
- Automated tests for login protection, data isolation and creation

## Tech stack
Python, Django, SQLite, HTML, CSS

## Run locally
```
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python manage.py makemigrations tracker
python manage.py migrate
python manage.py test
python manage.py runserver
```
Open http://127.0.0.1:8000

## Project structure
- `config/` settings and root URLs
- `tracker/` models, forms, views, URLs, tests
- `templates/` base layout, expense pages, login and signup pages
