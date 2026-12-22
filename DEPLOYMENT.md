# Phyzentis application setup

## Local development on Windows

Extract the archive into a new folder. In PowerShell, open that folder and run

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
$env:DJANGO_DEBUG = "True"
.\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/. Stop the development server with Ctrl+C.
Run the test suite with

```powershell
.\.venv\Scripts\python.exe manage.py test
```

## Linux application installation

These commands assume the archive has been uploaded to your home directory as
`phyzentis-app.zip`, Python 3.12 and its venv module are installed, and the
server operator has prepared the production environment for this application.
Use a fresh application directory. Preserve any existing database and uploaded
files separately if migrating an existing installation.

```bash
mkdir -p ~/apps/phyzentis
unzip ~/phyzentis-app.zip -d ~/apps/phyzentis
cd ~/apps/phyzentis
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate --noinput
python manage.py collectstatic --noinput
python manage.py test
python manage.py createsuperuser
```

To start the application for a local server-side check, with the production
environment already supplied to the process

```bash
gunicorn mysite.wsgi:application --bind 127.0.0.1:8001
```

Port 8001 is an example. Confirm it is available and use a distinct port for
each application. Ctrl+C stops this foreground process. Have the server
operator arrange persistent process management and public domain, static
files, and media integration alongside the other website before going live.
The app reads settings from environment variables. The example environment file
is not loaded automatically by Django.

## Data and updates

The archive contains application source only. It excludes the local database,
virtual environment, collected static files and uploaded media. The default
database is SQLite. Before updating an existing installation, back up its
database and media. Install updated dependencies, run migrations and collect
static files again, then restart the application process.

The lab dashboard lists assignments to all signed-in students. This matches
the current app's shared assignment model.
