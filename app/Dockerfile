FROM python:3.14.11-slim-trixie@sha256:03d49e06b761277805c529646a538515c22d7b1e2240fc62b704b0e027a2ae2e AS base

ENV PYTHONUNBUFFERED=1

RUN useradd --create-home app

WORKDIR /app

# deps go in before the code, so editing code doesn't trigger a full reinstall
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM base AS test

COPY requirements-dev.txt .
RUN pip install --no-cache-dir -r requirements-dev.txt
COPY . .
USER app
CMD ["pytest"]

FROM base

COPY . .
RUN mkdir -p staticfiles && chown app staticfiles

USER app

EXPOSE 8000
CMD ["sh", "-c", "python manage.py collectstatic --noinput && exec gunicorn config.wsgi --bind 0.0.0.0:8000 --workers 2"]