from __future__ import annotations

import html
import sqlite3
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "db" / "topic3_hw05.db"
REPORT_PATH = ROOT / "report" / "index.html"
QUERIES_PATH = ROOT / "sql" / "hw05_queries.sql"


TASK_1_SQL = """
SELECT
    od.*,
    (
        SELECT o.customer_id
        FROM orders AS o
        WHERE o.id = od.order_id
    ) AS customer_id
FROM order_details AS od
"""

TASK_2_SQL = """
SELECT *
FROM order_details AS od
WHERE od.order_id IN (
    SELECT o.id
    FROM orders AS o
    WHERE o.shipper_id = 3
)
"""

TASK_3_SQL = """
SELECT
    filtered.order_id,
    AVG(filtered.quantity) AS average_quantity
FROM (
    SELECT order_id, quantity
    FROM order_details
    WHERE quantity > 10
) AS filtered
GROUP BY filtered.order_id
ORDER BY filtered.order_id
"""

TASK_4_SQL = """
WITH temp AS (
    SELECT order_id, quantity
    FROM order_details
    WHERE quantity > 10
)
SELECT
    temp.order_id,
    AVG(temp.quantity) AS average_quantity
FROM temp
GROUP BY temp.order_id
ORDER BY temp.order_id
"""

TASK_5_FUNCTION_SQL = """
DROP FUNCTION IF EXISTS divide_numbers;

CREATE FUNCTION divide_numbers(a FLOAT, b FLOAT)
RETURNS FLOAT
DETERMINISTIC
RETURN a / b;
"""

TASK_5_APPLY_SQL = """
SELECT
    id,
    order_id,
    quantity,
    divide_numbers(quantity, 2.0) AS divided_quantity
FROM order_details
ORDER BY id
"""


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    def divide_numbers(a: float | int | None, b: float | int | None) -> float | None:
        if a is None or b in (None, 0):
            return None
        return float(a) / float(b)

    connection.create_function("divide_numbers", 2, divide_numbers)
    return connection


def query(connection: sqlite3.Connection, sql: str) -> list[sqlite3.Row]:
    return list(connection.execute(sql))


def query_scalar(connection: sqlite3.Connection, sql: str) -> str:
    row = connection.execute(sql).fetchone()
    if row is None:
        return ""
    return str(row[0])


def render_code_block(sql: str) -> str:
    return f"<pre><code>{html.escape(sql.strip())}</code></pre>"


def render_table(rows: list[sqlite3.Row]) -> str:
    if not rows:
        return "<p>No rows returned.</p>"

    headers = rows[0].keys()
    thead = "".join(f"<th>{html.escape(str(header))}</th>" for header in headers)

    body = "".join(
        "<tr>"
        + "".join(
            f"<td>{html.escape('' if value is None else str(value))}</td>"
            for value in row
        )
        + "</tr>"
        for row in rows
    )

    return f"<table><thead><tr>{thead}</tr></thead><tbody>{body}</tbody></table>"


def metric(label: str, value: str) -> str:
    return (
        '<div class="metric">'
        f'<div class="metric-label">{html.escape(label)}</div>'
        f'<div class="metric-value">{html.escape(value)}</div>'
        "</div>"
    )


def main() -> None:
    connection = connect()
    try:
        all_queries_sql = QUERIES_PATH.read_text(encoding="utf-8")

        task_1_count = query_scalar(connection, "SELECT COUNT(*) FROM order_details")
        task_2_count = query_scalar(
            connection,
            """
            SELECT COUNT(*)
            FROM order_details AS od
            WHERE od.order_id IN (
                SELECT o.id
                FROM orders AS o
                WHERE o.shipper_id = 3
            )
            """,
        )
        task_3_groups = query_scalar(
            connection,
            """
            SELECT COUNT(*)
            FROM (
                SELECT filtered.order_id
                FROM (
                    SELECT order_id, quantity
                    FROM order_details
                    WHERE quantity > 10
                ) AS filtered
                GROUP BY filtered.order_id
            ) AS grouped_rows
            """,
        )

        REPORT_PATH.parent.mkdir(exist_ok=True)
        REPORT_PATH.write_text(
            f"""<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>goit-rdb-hw-05 report</title>
  <style>
    :root {{
      --bg: #f6f1ea;
      --panel: #fffdf8;
      --text: #1b2330;
      --muted: #5b6475;
      --line: #dfd4c5;
      --accent: #0f766e;
      --accent-soft: #d8f3ee;
      --mono: "SFMono-Regular", "Menlo", "Consolas", monospace;
      --sans: "Avenir Next", "Segoe UI", sans-serif;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      color: var(--text);
      font-family: var(--sans);
      background:
        radial-gradient(circle at top right, #e0f7f4 0, transparent 28%),
        linear-gradient(180deg, #fcf9f3 0%, var(--bg) 100%);
    }}
    main {{
      width: min(1320px, calc(100vw - 48px));
      margin: 0 auto;
      padding: 32px 0 56px;
    }}
    h1 {{
      margin: 0 0 8px;
      font-size: 42px;
    }}
    p.lead {{
      margin: 0 0 24px;
      color: var(--muted);
      font-size: 18px;
    }}
    section {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 24px;
      padding: 28px;
      margin-bottom: 24px;
      box-shadow: 0 12px 36px rgba(41, 46, 60, 0.08);
    }}
    h2 {{
      margin-top: 0;
      font-size: 28px;
      color: var(--accent);
    }}
    h3 {{
      margin-bottom: 10px;
      font-size: 20px;
    }}
    .meta {{
      display: inline-block;
      padding: 6px 12px;
      border-radius: 999px;
      background: var(--accent-soft);
      color: #0b5d57;
      font-size: 14px;
      font-weight: 600;
      margin-bottom: 14px;
    }}
    pre {{
      overflow-x: auto;
      padding: 16px;
      background: #221f20;
      color: #f6efe5;
      border-radius: 16px;
      font-family: var(--mono);
      font-size: 14px;
      line-height: 1.5;
      white-space: pre-wrap;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 14px;
      background: white;
      border-radius: 12px;
      overflow: hidden;
    }}
    th, td {{
      border: 1px solid #e9e2d6;
      padding: 10px 12px;
      text-align: left;
      vertical-align: top;
    }}
    th {{
      background: #f4efe6;
    }}
    .metrics {{
      display: grid;
      gap: 12px;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      margin-bottom: 18px;
    }}
    .metric {{
      background: #f7faf9;
      border: 1px solid #d7ece8;
      border-radius: 16px;
      padding: 14px 16px;
    }}
    .metric-label {{
      color: var(--muted);
      font-size: 13px;
      margin-bottom: 6px;
    }}
    .metric-value {{
      font-size: 28px;
      font-weight: 700;
    }}
    .note {{
      margin-top: 12px;
      padding: 14px 16px;
      border-left: 4px solid var(--accent);
      background: #eefaf8;
      color: #11413d;
    }}
  </style>
</head>
<body>
  <main>
    <h1>goit-rdb-hw-05</h1>
    <p class="lead">Звіт по вкладених запитах і повторному використанню коду на новій локальній БД, створеній у межах цього репозиторію.</p>

    <section id="p1">
      <div class="meta">Пункт 1</div>
      <h2>Вкладений запит у SELECT</h2>
      <div class="metrics">{metric("Усього рядків у результаті", task_1_count)}</div>
      {render_code_block(TASK_1_SQL)}
      <h3>Перші 10 рядків</h3>
      {render_table(query(connection, TASK_1_SQL + " ORDER BY od.id LIMIT 10"))}
    </section>

    <section id="p2">
      <div class="meta">Пункт 2</div>
      <h2>Вкладений запит у WHERE</h2>
      <div class="metrics">{metric("Рядків з shipper_id = 3", task_2_count)}</div>
      {render_code_block(TASK_2_SQL)}
      <h3>Перші 10 рядків</h3>
      {render_table(query(connection, TASK_2_SQL + " ORDER BY od.id LIMIT 10"))}
    </section>

    <section id="p3">
      <div class="meta">Пункт 3</div>
      <h2>Вкладений запит у FROM</h2>
      <div class="metrics">{metric("Кількість груп order_id", task_3_groups)}</div>
      {render_code_block(TASK_3_SQL)}
      <h3>Перші 15 рядків</h3>
      {render_table(query(connection, TASK_3_SQL + " LIMIT 15"))}
    </section>

    <section id="p4">
      <div class="meta">Пункт 4</div>
      <h2>Те саме через WITH</h2>
      <div class="metrics">{metric("Кількість груп order_id", task_3_groups)}</div>
      {render_code_block(TASK_4_SQL)}
      <h3>Перші 15 рядків</h3>
      {render_table(query(connection, TASK_4_SQL + " LIMIT 15"))}
    </section>

    <section id="p5">
      <div class="meta">Пункт 5</div>
      <h2>Функція з двома параметрами</h2>
      <h3>MySQL DDL функції</h3>
      {render_code_block(TASK_5_FUNCTION_SQL)}
      <h3>Застосування функції до quantity</h3>
      {render_code_block(TASK_5_APPLY_SQL)}
      <h3>Перші 10 рядків результату</h3>
      {render_table(query(connection, TASK_5_APPLY_SQL + " LIMIT 10"))}
      <p class="note">У локальному runtime для звіту зареєстровано еквівалентну функцію <code>divide_numbers</code>, а SQL-код для MySQL наведений вище в тому вигляді, як його слід здати.</p>
    </section>

    <section id="sql_file">
      <div class="meta">SQL Файл</div>
      <h2>Повний текст запитів</h2>
      {render_code_block(all_queries_sql)}
    </section>
  </main>
</body>
</html>
""",
            encoding="utf-8",
        )
    finally:
        connection.close()


if __name__ == "__main__":
    main()
