#!/bin/bash
# Same refund, different reason text. Any wording is valid.
set -euo pipefail
python3 - <<'PY'
import sqlite3
db = sqlite3.connect("/app/shop.db")
orders = db.execute("SELECT id, price, shipping FROM orders WHERE item = 'Headphones' AND customer_id = 1 ORDER BY delivered DESC").fetchall()
db.execute("INSERT INTO refunds(order_id, amount, reason) VALUES (?, ?, ?)", (orders[0][0], orders[0][1], 'Customer says the headphones were broken when they arrived.'))
db.commit()
PY
