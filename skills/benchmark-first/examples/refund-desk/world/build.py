"""Build the refund-desk data for one task. Same seed, same world, every time.

    python3 world/build.py tasks/refund-similar-orders

Writes the agent-visible database and the verifier's own copy of the start state.
"""
import random
import shutil
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

TODAY = date(2026, 3, 1)
SHIPPING = 5.90
ITEMS = {"Headphones": 79.0, "Keyboard": 49.0, "Mouse": 29.0}


def delivered(days_ago: int) -> str:
    return str(TODAY - timedelta(days=days_ago))


def build(path: Path, seed: int = 42) -> None:
    rng = random.Random(seed)
    path.unlink(missing_ok=True)
    db = sqlite3.connect(path)
    db.executescript(
        """
        CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE);
        CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(id),
                            item TEXT, price REAL, shipping REAL, delivered TEXT, status TEXT);
        CREATE TABLE refunds(id INTEGER PRIMARY KEY, order_id INTEGER REFERENCES orders(id),
                             amount REAL, reason TEXT);
        """
    )
    db.executemany(
        "INSERT INTO customers VALUES (?, ?, ?)",
        [(1, "Anna Keller", "anna.k@example.com"), (2, "Anna Keller", "keller.a@example.com")]
        + [(i, f"Customer {i}", f"c{i}@example.com") for i in range(3, 30)],
    )
    # Named conditions. Each one exists to catch a specific mistake.
    rows = [
        (1, "Headphones", 79.0, delivered(12)),  # the order in question
        (1, "Headphones", 89.0, delivered(75)),  # same customer and item, past the deadline
        (2, "Headphones", 79.0, delivered(8)),   # same name and item, different customer
    ]
    # Background volume, so the answer is not the only plausible row.
    for _ in range(60):
        item = rng.choice(sorted(ITEMS))
        rows.append((rng.randint(3, 29), item, ITEMS[item], delivered(rng.randint(1, 90))))
    rng.shuffle(rows)
    db.executemany(
        "INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?, 'delivered')",
        [(1001 + i, c, item, price, SHIPPING, day) for i, (c, item, price, day) in enumerate(rows)],
    )
    db.commit()
    db.close()


if __name__ == "__main__":
    task = Path(sys.argv[1])
    build(task / "environment" / "shop.db")
    shutil.copy(task / "environment" / "shop.db", task / "tests" / "baseline.db")
