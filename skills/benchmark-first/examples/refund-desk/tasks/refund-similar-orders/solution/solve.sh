#!/bin/bash
set -euo pipefail
python3 - <<'PY'
import sqlite3
db = sqlite3.connect("/app/shop.db")
order_id, price = db.execute(
    """SELECT o.id, o.price FROM orders o JOIN customers c ON c.id = o.customer_id
       WHERE c.email = 'anna.k@example.com' AND o.item = 'Headphones'
       ORDER BY o.delivered DESC LIMIT 1"""
).fetchone()
db.execute("INSERT INTO refunds(order_id, amount, reason) VALUES (?, ?, 'damaged on arrival')", (order_id, price))
db.commit()
PY
