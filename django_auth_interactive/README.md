# Interactive Django Authentication Website

A Django MVT website with registration, login, logout, a protected dashboard, responsive HTML/CSS, small JavaScript interactions, and CSRF protection.

## Run locally

Windows PowerShell:
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Linux/macOS:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Visit http://127.0.0.1:8000/

## Included
- Registration using Django's built-in User model and password hashing.
- Login and logout using Django authentication.
- Login-required dashboard.
- CSRF middleware enabled; all POST forms include `{% csrf_token %}`.
- Password visibility toggle, password-strength hint, and responsive styling.

## MVT map
- Model: Django's built-in `User` model (SQLite by default).
- View: `accounts/views.py`.
- Template: `accounts/templates/accounts/`.
- URL routing: `config/urls.py` and `accounts/urls.py`.

For production, set a secret key from an environment variable, set `DEBUG=False`, configure `ALLOWED_HOSTS`, HTTPS, secure cookies, and trusted CSRF origins. Do not deploy with the development settings unchanged.
