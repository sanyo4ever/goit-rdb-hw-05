import { chromium } from "playwright";

const adminerUrl = "http://127.0.0.1:8081/adminer.php";
const queryPagePath =
  "adminer.php?server=127.0.0.1%3A3307&username=hw05&db=topic3_hw05&sql=";

const queries = [
  {
    file: "screenshots/p1.png",
    limit: "10",
    sql: `SELECT
    od.*,
    (
        SELECT o.customer_id
        FROM orders AS o
        WHERE o.id = od.order_id
    ) AS customer_id
FROM order_details AS od;`,
  },
  {
    file: "screenshots/p2.png",
    limit: "10",
    sql: `SELECT *
FROM order_details AS od
WHERE od.order_id IN (
    SELECT o.id
    FROM orders AS o
    WHERE o.shipper_id = 3
);`,
  },
  {
    file: "screenshots/p3.png",
    limit: "15",
    sql: `SELECT
    filtered.order_id,
    AVG(filtered.quantity) AS average_quantity
FROM (
    SELECT order_id, quantity
    FROM order_details
    WHERE quantity > 10
) AS filtered
GROUP BY filtered.order_id;`,
  },
  {
    file: "screenshots/p4.png",
    limit: "15",
    sql: `WITH temp AS (
    SELECT order_id, quantity
    FROM order_details
    WHERE quantity > 10
)
SELECT
    temp.order_id,
    AVG(temp.quantity) AS average_quantity
FROM temp
GROUP BY temp.order_id;`,
  },
  {
    file: "screenshots/p5.png",
    limit: "10",
    sql: `DROP FUNCTION IF EXISTS divide_numbers;
CREATE FUNCTION divide_numbers(a FLOAT, b FLOAT)
RETURNS FLOAT
DETERMINISTIC
RETURN a / b;
SELECT
    id,
    order_id,
    quantity,
    divide_numbers(quantity, 2.0) AS divided_quantity
FROM order_details;`,
  },
];

async function login(page) {
  await page.goto(adminerUrl, { waitUntil: "networkidle" });
  await page.locator('input[name="auth[server]"]').fill("127.0.0.1:3307");
  await page.locator('input[name="auth[username]"]').fill("hw05");
  await page.locator('input[name="auth[password]"]').fill("hw05pass");
  await page.locator('input[name="auth[db]"]').fill("topic3_hw05");
  await page.getByRole("button", { name: "Login" }).click();
  await page.waitForLoadState("networkidle");
}

const browser = await chromium.launch({ headless: true });
const context = await browser.newContext({
  viewport: { width: 1600, height: 2200 },
  deviceScaleFactor: 1.5,
});

const page = await context.newPage();
await login(page);

for (const query of queries) {
  await page.goto(`http://127.0.0.1:8081/${queryPagePath}`, {
    waitUntil: "networkidle",
  });
  await page.locator('textarea[name="query"]').evaluate((element, value) => {
    element.value = value;
    element.dispatchEvent(new Event("input", { bubbles: true }));
    element.dispatchEvent(new Event("change", { bubbles: true }));
  }, query.sql);

  const limitInput = page.locator('input[name="limit"]');
  await limitInput.evaluate((element, value) => {
    element.value = value;
    element.dispatchEvent(new Event("input", { bubbles: true }));
    element.dispatchEvent(new Event("change", { bubbles: true }));
  }, query.limit);

  await page.getByRole("button", { name: "Execute" }).click();
  await page.waitForLoadState("networkidle");

  const content = page.locator("#content");
  await content.screenshot({ path: query.file });
}

await browser.close();
