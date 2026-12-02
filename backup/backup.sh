#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")/.."
name=$(basename "$PWD")
dir=/mnt/data/backups/$name
stamp=$(date +%F-%H%M)
db=$dir/$name-$stamp.dump
files=$dir/$name-files-$stamp.tar.gz
trap 'rm -f "$db.part" "$files.part"' EXIT
mkdir -p "$dir"
docker compose exec -T db pg_dump -U hertzfox -Fc hertzfox > "$db.part"
mv "$db.part" "$db"
tar -czf "$files.part" --ignore-failed-read .env .vscode .claude CLAUDE.md .git/info/exclude
mv "$files.part" "$files"
find "$dir" -type f -mtime +30 -delete