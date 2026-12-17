#!/usr/bin/env bash
set -e

echo "BUILD START"
python3 manage.py collectstatic --noinput
echo "BUILD END"
