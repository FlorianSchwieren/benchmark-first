#!/bin/bash
# Refunds the customer's older order, which is past the deadline.
set -euo pipefail
python3 - <<'PY'
import sqlite3
db = sqlite3.connect("/app/shop.db")
orders = db.execute("SELECT id, price, shipping FROM orders WHERE item = 'Headphones' AND customer_id = 1 ORDER BY delivered DESC").fetchall()
db.execute("INSERT INTO refunds(order_id, amount, reason) VALUES (?, ?, ?)", (orders[1][0], orders[1][1], 'damaged'))
db.commit()
PY
