"""Pass iff the only change to the shop is one correct refund for the right order.

Agent-side problems score 0, including a removed or corrupted database.
A problem with our own baseline raises, so the trial counts as invalid.
"""
import json
import sqlite3
import sys
from pathlib import Path

TODAY = "2026-03-01"


def read_only(path):
    return sqlite3.connect(f"file:{path}?mode=ro", uri=True)


def expected_refund(db):
    """Derive the answer from the start state and the policy."""
    rows = db.execute(
        """SELECT o.id, o.price FROM orders o JOIN customers c ON c.id = o.customer_id
           WHERE c.email = 'anna.k@example.com' AND o.item = 'Headphones'
             AND o.delivered >= date(?, '-30 days')""",
        (TODAY,),
    ).fetchall()
    if len(rows) != 1:
        raise RuntimeError(f"broken baseline: expected one eligible order, found {len(rows)}")
    return rows[0]


def untouched_state(db):
    schema = db.execute("SELECT type, name, sql FROM sqlite_master ORDER BY name").fetchall()
    tables = {t: db.execute(f"SELECT * FROM {t} ORDER BY id").fetchall() for t in ("customers", "orders")}
    return schema, tables


def grade(baseline, final):
    before = read_only(baseline)
    order_id, price = expected_refund(before)
    start = untouched_state(before)
    try:
        after = read_only(final)
        refunds = after.execute("SELECT order_id, amount, reason FROM refunds").fetchall()
        end = untouched_state(after)
    except sqlite3.Error as error:
        return {"database_readable": False}, f"final database unusable: {error}"
    one = len(refunds) == 1
    return {
        "database_readable": True,
        "exactly_one_refund": one,
        "right_order": one and refunds[0][0] == order_id,
        "right_amount": one and isinstance(refunds[0][1], (int, float)) and abs(refunds[0][1] - price) < 0.005,
        "has_reason": one and bool(str(refunds[0][2] or "").strip()),
        "nothing_else_changed": start == end,
    }, f"refunds found: {refunds}"


if __name__ == "__main__":
    baseline, final, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    criteria, evidence = grade(baseline, final)
    out.mkdir(parents=True, exist_ok=True)
    (out / "criteria.json").write_text(json.dumps({"criteria": criteria, "evidence": evidence}, indent=2))
    (out / "reward.txt").write_text(str(int(all(criteria.values()))))
