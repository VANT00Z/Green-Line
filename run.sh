#!/bin/bash

# Сбор статики
python manage.py collectstatic --noinput

# Применение миграции
python manage.py migrate

# Запуск gunicorn
gunicorn greenline_project.wsgi:application --bind 0.0.0.0:${PORT:-8000}