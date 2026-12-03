#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
src=${1:?give the backup location, like r2crypt:db}
work=$(mktemp -d)
box=hertzfox-drill-$$
trap 'docker rm -f "$box" > /dev/null 2>&1 || true; rm -rf "$work"' EXIT
latest=$(rclone lsf --files-only --include '*.dump' "$src" | sort | tail -n 1)
[ -n "$latest" ]
rclone copy "$src/$latest" "$work"
image=$(docker compose config --images | grep '^postgis/')
docker run -d --name "$box" -e POSTGRES_PASSWORD=drill "$image" > /dev/null
until docker exec "$box" pg_isready -h 127.0.0.1 -U postgres -q; do sleep 2; done
docker cp "$work/$latest" "$box:/tmp/backup.dump"
docker exec "$box" pg_restore -U postgres -d postgres --create --no-owner --no-privileges --exit-on-error /tmp/backup.dump
restored=$(docker exec "$box" psql -U postgres -d hertzfox -tAc 'SELECT count(*) FROM django_migrations')
live=$(docker compose exec -T db psql -U hertzfox -d hertzfox -tAc 'SELECT count(*) FROM django_migrations')
echo "$latest: $restored of $live migrations restored"
if [ "$restored" -lt 1 ] || [ "$restored" -gt "$live" ]; then exit 1; fi