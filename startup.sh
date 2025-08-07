#!/bin/bash
set -e

sleep 5


# Выполняем миграции
alembic upgrade head

# Наполняем базу данных
python src/scripts/seed_db.py

exec uvicorn main:app --host 0.0.0.0 --port 8002