# Enterprise AI Event Management Platform

An enterprise-level AI platform built with Django, Machine Learning, OpenAI API, and Retrieval-Augmented Generation (RAG).

## Project Status

🚧 Under Development

## Tech Stack

- Python
- Django
- Machine Learning
- OpenAI API
- MySQL
- Docker
- RAG

## Local development

Use Python 3.12 or newer. From the project root:

```sh
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

Create the local secret once (skip this step if `.env` already exists):

```sh
python - <<'PY'
import os
import secrets

fd = os.open(".env", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, "w") as env_file:
    env_file.write("DJANGO_SECRET_KEY=" + secrets.token_urlsafe(64) + "\n")
PY
```

This refuses to overwrite an existing file and never prints the key.
`.env.example` documents the variable without containing a real secret.
Django automatically loads the ignored `.env` file on each start; an externally
set `DJANGO_SECRET_KEY` takes precedence. Missing or blank keys stop startup.
Keep `.env` private and do not reuse its development key in production.

```sh
python manage.py check
python manage.py test
python manage.py migrate
python manage.py runserver
```

For subsequent sessions, activate `venv` and run the server; no new key is needed.
These settings are for local development (`DEBUG=True`), not production deployment.
