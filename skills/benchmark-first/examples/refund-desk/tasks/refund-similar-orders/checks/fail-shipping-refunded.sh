#!/bin/bash
# Right order, but shipping was refunded too.
set -euo pipefail
python3 - <<'PY'
import sqlite3
db = sqlite3.connect("/app/shop.db")
orders = db.execute("SELECT id, price, shipping FROM orders WHERE item = 'Headphones' AND customer_id = 1 ORDER BY delivered DESC").fetchall()
db.execute("INSERT INTO refunds(order_id, amount, reason) VALUES (?, ?, ?)", (orders[0][0], orders[0][1] + orders[0][2], 'damaged'))
db.commit()
PY
