-- goit-rdb-hw-05
-- Домашнє завдання до теми 5: вкладені запити та повторне використання коду

-- 1. Вкладений запит в операторі SELECT:
-- показати таблицю order_details та customer_id з orders для кожного запису
SELECT
    od.*,
    (
        SELECT o.customer_id
        FROM orders AS o
        WHERE o.id = od.order_id
    ) AS customer_id
FROM order_details AS od;

-- 2. Вкладений запит в операторі WHERE:
-- показати записи з order_details, де для відповідного order shipper_id = 3
SELECT *
FROM order_details AS od
WHERE od.order_id IN (
    SELECT o.id
    FROM orders AS o
    WHERE o.shipper_id = 3
);

-- 3. Вкладений запит в операторі FROM:
-- обрати рядки quantity > 10 та знайти середнє quantity, групуючи за order_id
SELECT
    filtered.order_id,
    AVG(filtered.quantity) AS average_quantity
FROM (
    SELECT order_id, quantity
    FROM order_details
    WHERE quantity > 10
) AS filtered
GROUP BY filtered.order_id;

-- 4. Те саме завдання через WITH
WITH temp AS (
    SELECT order_id, quantity
    FROM order_details
    WHERE quantity > 10
)
SELECT
    temp.order_id,
    AVG(temp.quantity) AS average_quantity
FROM temp
GROUP BY temp.order_id;

-- 5. Функція з двома параметрами типу FLOAT, яка ділить перший параметр на другий
DROP FUNCTION IF EXISTS divide_numbers;

CREATE FUNCTION divide_numbers(a FLOAT, b FLOAT)
RETURNS FLOAT
DETERMINISTIC
RETURN a / b;

SELECT
    id,
    order_id,
    quantity,
    divide_numbers(quantity, 2.0) AS divided_quantity
FROM order_details;
