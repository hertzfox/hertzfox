# Hertzfox

An open guide to radio frequencies, built like Wikipedia, at [hertzfox.com](https://hertzfox.com). The site will write a page for every band, frequency and station from public data, link them together, and let listeners report what they hear, next to live space weather and propagation estimates.

The project is in its early stages. The infrastructure comes first, so the live site shows a placeholder for now.

## How it runs

Everything runs in Docker Compose:

- **web**: nginx serves static files and passes everything else to the app
- **app**: Django served by gunicorn
- **worker**: the same image running scheduled jobs
- **db**: PostgreSQL 19 with PostGIS
- **tunnel**: cloudflared, which connects the site to Cloudflare

## Running it

If you intend to run it, you need Docker with the Compose plugin and a Cloudflare Tunnel token.

First, create a `.env` file next to `compose.yaml`:

| Variable | What it is |
| --- | --- |
| `TUNNEL_TOKEN` | Your Cloudflare Tunnel's token |
| `DJANGO_SECRET_KEY` | A long random string |
| `DJANGO_DEBUG` | `0`, or `1` while developing |
| `DJANGO_ALLOWED_HOSTS` | Your hostnames, separated by commas |
| `POSTGRES_PASSWORD` | A long random string |

Then build, set up the database and start:

```bash
docker compose build
docker compose run --rm app python manage.py migrate
docker compose up -d
```

In Cloudflare, point your tunnel's public hostname to `http://web:80`.

## Tests

```bash
docker compose run --rm --build test
```

GitHub Actions runs the same command on every push. A Locust load test lives in `loadtest/`.

## Security

Please report security problems by email, as described in [SECURITY.md](SECURITY.md), not in a public issue.

## License

The code is licensed under the [GNU Affero General Public License v3.0](LICENSE). Listener reports will be published as open data under the Open Database License (ODbL).