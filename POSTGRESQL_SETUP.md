# Инструкция по настройке PostgreSQL

## Шаг 1: Установка PostgreSQL

Если PostgreSQL еще не установлен, скачайте и установите его с официального сайта:
https://www.postgresql.org/download/windows/

## Шаг 2: Создание базы данных

После установки PostgreSQL выполните следующие команды:

1. Откройте командную строку или PowerShell
2. Подключитесь к PostgreSQL:
   ```bash
   psql -U postgres
   ```

3. Создайте базу данных:
   ```sql
   CREATE DATABASE greenline_db;
   ```

4. Создайте пользователя (если нужно):
   ```sql
   CREATE USER postgres WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE greenline_db TO postgres;
   ```

5. Выйдите из psql:
   ```sql
   \q
   ```

## Шаг 3: Настройка переменных окружения (опционально)

Для безопасности рекомендуется использовать переменные окружения вместо хранения паролей в коде.

### Windows (PowerShell):
```powershell
$env:DB_NAME="greenline_db"
$env:DB_USER="postgres"
$env:DB_PASSWORD="your_password"
$env:DB_HOST="localhost"
$env:DB_PORT="5432"
```

### Или создайте файл .env (требует установки python-dotenv):
```env
DB_NAME=greenline_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

## Шаг 4: Применение миграций

После настройки базы данных выполните:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Проверка подключения

Для проверки подключения к базе данных можно использовать:

```bash
python manage.py dbshell
```

Если подключение успешно, вы увидите приглашение psql.

