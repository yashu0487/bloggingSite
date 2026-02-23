# Simple Blogging Site (Flask + Markdown)

Features:

- User registration and login (Flask-Login)
- Create / Read / Update / Delete posts
- Markdown support using `markdown2`
- SQLite database via SQLAlchemy

Quick start

1. Create and activate a Python virtual environment (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Run the app:

```powershell
python run.py
```

3. Open http://127.0.0.1:5000

Notes

- Database file `app.db` will be created in the project root.
- Set `SECRET_KEY` env var in production.
