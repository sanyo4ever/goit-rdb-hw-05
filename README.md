# goit-rdb-hw-05

Домашнє завдання до теми 5: вкладені запити та повторне використання коду.

У репозиторії:

- [Усі SQL-запити для ДЗ5](sql/hw05_queries.sql)
- [MySQL-схема для локального MariaDB runtime](sql/runtime/topic3_schema_mysql.sql)
- [CSV-датасет з теми 3](data/README.md)
- [Звіт зі скріншотами та результатами](report/index.html)
- [Скріншоти для LMS](screenshots/README.md)

У межах цього репозиторію створюється нова локальна база даних `topic3_hw05` з нуля на основі CSV-файлів з папки `data/topic3/`.

Щоб перевідтворити локальні артефакти:

1. `python3 scripts/setup_sqlite_db.py`
2. `python3 scripts/generate_report.py`
3. `npm install`
4. `npx playwright install chromium`
5. `npm run screenshots`

Після цього будуть створені:

- локальна SQLite-база у `db/topic3_hw05.db`
- HTML-звіт у `report/index.html`
- скріншоти у `screenshots/`

Для пункту 5 MySQL-функція збережена в [sql/hw05_queries.sql](sql/hw05_queries.sql). У локальному звіті показано також результат її застосування до `order_details.quantity`.

## MariaDB + Web UI

Для реального MySQL-сумісного виконання можна використати локальний MariaDB runtime:

1. Ініціалізувати та запустити локальний сервер MariaDB.
2. Виконати `python3 scripts/setup_mariadb_db.py` у локальному `.venv` з установленим `mysql-connector-python`.
3. Відкрити Adminer або інший веб-інтерфейс і підключитися до:
   - server: `127.0.0.1:3307`
   - username: `hw05`
   - password: `hw05pass`
   - database: `topic3_hw05`

У цьому середовищі вже можна виконувати MySQL-специфічний пункт 5 з `DROP FUNCTION IF EXISTS` і `CREATE FUNCTION`.
