from __future__ import annotations

import csv
import sqlite3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DB_DIR = ROOT / "db"
DATA_DIR = ROOT / "data" / "topic3"
SCHEMA_PATH = ROOT / "sql" / "runtime" / "topic3_schema_sqlite.sql"


def import_csv(connection: sqlite3.Connection, table_name: str, csv_path: Path) -> None:
    with csv_path.open("r", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        field_names = reader.fieldnames or []
        placeholders = ", ".join("?" for _ in field_names)
        columns = ", ".join(field_names)
        sql = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})"
        rows = [tuple(row[column] for column in field_names) for row in reader]
        connection.executemany(sql, rows)


def main() -> None:
    DB_DIR.mkdir(exist_ok=True)
    db_path = DB_DIR / "topic3_hw05.db"
    if db_path.exists():
        db_path.unlink()

    connection = sqlite3.connect(db_path)
    try:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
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
            import_csv(connection, table_name, DATA_DIR / f"{table_name}.csv")
        connection.commit()

        for table_name in import_order:
            count = connection.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
            print(f"{table_name}: {count}")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
