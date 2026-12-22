# PhySim — PythonAnywhere deployment

## 1. Upload
Upload the project folder/ZIP to PythonAnywhere and extract it so `manage.py` is at:

`/home/YOURUSERNAME/mysite/manage.py`

## 2. Virtual environment

```bash
mkvirtualenv --python=/usr/bin/python3.10 physim-venv
workon physim-venv
cd ~/mysite
pip install -r requirements.txt
```

## 3. Database

```bash
python manage.py migrate
python manage.py collectstatic --noinput
```

The new migration creates saved experiments, assignments and submissions.

## 4. Web app

PythonAnywhere → Web → Manual configuration.

Source/working directory:

`/home/YOURUSERNAME/mysite`

Virtualenv:

`/home/YOURUSERNAME/.virtualenvs/physim-venv`

WSGI:

```python
import os, sys
path = '/home/YOURUSERNAME/mysite'
if path not in sys.path:
    sys.path.insert(0, path)
os.environ['DJANGO_SETTINGS_MODULE'] = 'mysite.settings'
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Static files:

`/static/` → `/home/YOURUSERNAME/mysite/staticfiles`

## 5. Production environment variables

Set a real secret key in the PythonAnywhere environment:

`DJANGO_SECRET_KEY=YOUR_LONG_RANDOM_SECRET`

`DJANGO_DEBUG=False`

The settings file reads these values. Do not commit your real secret key.

## 6. Important if you already have data

Back up your existing `db.sqlite3` before replacing the project. Then run migrations against that database. Do not delete it if you need existing users.

## 7. Teacher accounts

Django staff accounts are treated as teacher accounts. Create one with:

```bash
python manage.py createsuperuser
```

or mark an existing user as staff from `/admin/`.

## 8. Features added

- White / sky-blue responsive interface
- Search and category filters
- Live graphs
- Measurement log
- Experiment mode and notes
- Saved experiments
- Printable lab reports / Save as PDF from browser
- Teacher assignment dashboard
- Student assignment submission
- Equation explanations that react to parameters
- Reusable physics-core JavaScript primitives
- Mobile responsive layout
- Live parameter changes during animation
