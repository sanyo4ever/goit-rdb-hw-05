from __future__ import annotations

import csv
from pathlib import Path

import mysql.connector


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "topic3"
SCHEMA_PATH = ROOT / "sql" / "runtime" / "topic3_schema_mysql.sql"

MYSQL_CONFIG = {
    "host": "127.0.0.1",
    "port": 3307,
    "user": "root",
    "password": "",
    "autocommit": True,
}


def execute_schema() -> None:
    connection = mysql.connector.connect(**MYSQL_CONFIG)
    try:
        cursor = connection.cursor()
        script = SCHEMA_PATH.read_text(encoding="utf-8")
        for statement in script.split(";"):
            sql = statement.strip()
            if sql:
                cursor.execute(sql)
        cursor.close()
    finally:
        connection.close()


def import_table(table_name: str) -> int:
    connection = mysql.connector.connect(database="topic3_hw05", **MYSQL_CONFIG)
    try:
        cursor = connection.cursor()
        csv_path = DATA_DIR / f"{table_name}.csv"
        with csv_path.open("r", encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source)
            field_names = reader.fieldnames or []
            placeholders = ", ".join(["%s"] * len(field_names))
            columns = ", ".join(f"`{name}`" for name in field_names)
            sql = f"INSERT INTO `{table_name}` ({columns}) VALUES ({placeholders})"

            rows = []
            for row in reader:
                rows.append(
                    tuple(None if row[name] == "" else row[name] for name in field_names)
                )

            cursor.executemany(sql, rows)
            connection.commit()
            return cursor.rowcount
    finally:
        connection.close()


def count_rows(table_name: str) -> int:
    connection = mysql.connector.connect(database="topic3_hw05", **MYSQL_CONFIG)
    try:
        cursor = connection.cursor()
        cursor.execute(f"SELECT COUNT(*) FROM `{table_name}`")
        return int(cursor.fetchone()[0])
    finally:
        connection.close()


def main() -> None:
    execute_schema()
    import_order = [
        "categories",
        "customers",
        "employees",
        "suppliers",
        "shippers",
        "products",
        "orders",
        "order_details",
    ]

    for table_name in import_order:
        inserted = import_table(table_name)
        print(f"imported {table_name}: {inserted}")

    print()
    for table_name in import_order:
        print(f"{table_name}: {count_rows(table_name)}")


if __name__ == "__main__":
    main()
