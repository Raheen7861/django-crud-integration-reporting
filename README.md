# Django + PostgreSQL Demo (No Docker)

## Features
- CRUD REST APIs: Products and Orders (with nested OrderItems)
- Third-party API integration: currency exchange rates stored in DB
- Reporting: Revenue per day API + simple Chart.js dashboard

## Setup (VSCode)
### 1 Create venv + install
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
