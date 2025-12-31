# Django + PostgreSQL Demo (No Docker)

# Features
- CRUD REST APIs: Products and Orders (with nested OrderItems)
- Third-party API integration: currency exchange rates stored in DB
- Reporting: Revenue per day API + simple Chart.js dashboard

# Setup (VSCode)
Create venv + install

python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt


# Install dependencies
pip install -r requirements.txt


# PostgreSQL DB setup (run in psql or pgAdmin)
CREATE DATABASE demo_db;
CREATE USER demo_user WITH PASSWORD 'demo_pass';
ALTER DATABASE demo_db OWNER TO demo_user;
GRANT ALL PRIVILEGES ON DATABASE demo_db TO demo_user;

#Run migrations
python manage.py makemigrations
python manage.py migrate

#Create admin user
python manage.py createsuperuser

#Start server
python manage.py runserver
Open: http://127.0.0.1:8000/

## Demo Walkthrough
Step 1: Admin Panel (prove DB + models + auth)
Open http://127.0.0.1:8000/admin/ and login using superuser credentials. Shows Products, Orders, Order Items.

Step 2: Create Products (CRUD Create + Read)
Open http://127.0.0.1:8000/api/catalog/products/ and create two products using the form at the bottom:
Pen price 10.00
Notebook price 50.00
Refresh and they appear in results.

Step 3: Update Product (CRUD Update)
Open http://127.0.0.1:8000/api/catalog/products/1/ and update price(PUT). Refresh and show updated value.

Step 4: Create Order (CRUD Create with nested items)
Open http://127.0.0.1:8000/api/orders/orders/ and POST:
{
  "customer_name": "Raheen",
  "items": [
    {"product": 1, "quantity": 2},
    {"product": 2, "quantity": 1}
  ]
}
Refresh and see the order is created with items.

Step 5: Third-Party API Integration (POST pull + store snapshot)

# Run in PowerShell:
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/api/integrations/exchange-rates/pull?base=USD"
Show output fields id, base, date, rates_count.

Step 6: Read Stored Snapshot (GET from DB)
Open http://127.0.0.1:8000/api/integrations/exchange-rates/latest?base=USD and show rates JSON (this is read from DB snapshot).

Step 7: Reporting Dashboard (Visualization from DB)
Open http://127.0.0.1:8000/api/reporting/dashboard and show Revenue Per Day chart. If chart is empty, create one more order and refresh.

## API Endpoints Summary
Products CRUD: http://127.0.0.1:8000/api/catalog/products/
Product detail: http://127.0.0.1:8000/api/catalog/products/{id}/
Orders CRUD: http://127.0.0.1:8000/api/orders/orders/
Order detail: http://127.0.0.1:8000/api/orders/orders/{id}/
Pull Exchange Rates (POST): http://127.0.0.1:8000/api/integrations/exchange-rates/pull?base=USD
Latest Exchange Rates (GET): http://127.0.0.1:8000/api/integrations/exchange-rates/latest?base=USD
Revenue data (GET): http://127.0.0.1:8000/api/reporting/revenue-per-day
Dashboard: http://127.0.0.1:8000/api/reporting/dashboard


