#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")/.."
name=$(basename "$PWD")
dir=/mnt/data/backups/$name
file=$dir/$name-$(date +%F-%H%M).dump
trap 'rm -f "$file.part"' EXIT
mkdir -p "$dir"
docker compose exec -T db pg_dump -U hertzfox -Fc hertzfox > "$file.part"
mv "$file.part" "$file"
find "$dir" -name '*.dump' -mtime +30 -delete