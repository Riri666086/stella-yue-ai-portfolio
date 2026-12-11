# Stella Yue Django AI Portfolio

This is a straightforward Django portfolio for MIS 4357. It presents five verified projects, a resume, professional background, and Stella's Chatbase personal assistant.

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Project records are seeded by the migration. Django Admin is available at `/admin/` for authenticated content management; public visitors do not need an account.

## Deployment notes

For Render, use the included `render.yaml` blueprint. It generates a secret key, runs migrations and `collectstatic`, and starts Gunicorn with WhiteNoise. The optional `DATABASE_URL` setting supports PostgreSQL when a database is attached; without it, the free web service uses SQLite and project data is restored by migrations, but admin edits are not durable across filesystem replacement. Do not commit credentials, private source-project files, or Chatbase identity-verification secrets.

The Chatbase floating widget is included in `templates/base.html`; the official snippet is also preserved in `Chatbase/CHATBASE_EMBED.txt`.

The Rally League project remains its original Flask application and is not converted into Django.

## GitHub and Render release

Create a new empty GitHub repository for this portfolio only, then push the contents of this folder after reviewing the tracked file list. In Render, choose **New Web Service**, connect that repository, or apply `render.yaml` as a Blueprint. Keep the generated `SECRET_KEY` private. If a persistent database is required for Django Admin edits, attach PostgreSQL and set `DATABASE_URL`; the public portfolio itself does not require visitor accounts.
