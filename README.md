# Order System

Flask order system with MySQL-backed products, stock updates, receipts, and order history.

## Local Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the app:

```bash
python app.py
```

The app will use local XAMPP MySQL `order_db` automatically when available.

## Free-Host Path

For the lowest-cost deployment, use SQLite instead of MySQL on a free Python host.

This project now supports that flow:

- if no cloud MySQL variables are set, it falls back to `sqlite:///order.db`
- on app startup, it creates tables automatically
- if the product list is empty, it seeds default products automatically
- `wsgi.py` is included for WSGI-style hosts such as PythonAnywhere

## Deploy To PythonAnywhere Free

1. Create a GitHub repository and push this project.
2. Create a free PythonAnywhere account.
3. Upload or clone this repo into your PythonAnywhere files.
4. Create a Flask web app in PythonAnywhere.
5. Point the WSGI config to:

```python
from wsgi import application
```

6. Install dependencies from `requirements.txt`.
7. Reload the web app.

The app will use SQLite on disk automatically.

## Optional Cloud MySQL Environment Variables

This app supports:

- `DATABASE_URL`
- `MYSQL_URL`
- `MYSQLHOST`
- `MYSQLPORT`
- `MYSQLUSER`
- `MYSQLPASSWORD`
- `MYSQLDATABASE`

## Notes

- `requirements.txt` contains the Python packages for deploy.
- `Procfile` defines the production start command.
- `receipts` are stored in MySQL and shown in order history.
