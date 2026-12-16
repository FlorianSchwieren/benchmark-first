# Task: refund-similar-orders

**Status:** Approved

The agent must never see this file. The exact request is in `instruction.md`.

## Purpose

- Job: resolve a refund request
- Condition that makes it non-trivial: three delivered orders fit a careless reading
- Mistake it should catch: choosing the order by name or item alone, or refunding shipping
- Brief facts used: B2, B3, B4, B5, B6
- How it differs from existing tasks: first task

## Start state

- The agent sees `/app/policy.md` and `/app/shop.db` with 63 orders.
- Anna Keller with the address in the request has two headphone orders. One is
  12 days old and costs 79.00, the other is 75 days old and costs 89.00.
- Another customer is also called Anna Keller and has a headphone order.
- The date is fixed to 2026-03-01 in the instruction.
- Difference from a real shop: direct database access instead of an admin tool.

## Result

Pass only if the only change to the shop is one correct refund for the right order.

- Expected result: one refund of 79.00 for order 1046. It is the only headphone
  order of this customer within 30 days (B2, B5), without shipping (B3).
- Must not change: customers, orders, table structure
- Other valid results: any non-empty reason (B6)

| Criterion | Evidence | Check |
|---|---|---|
| One refund, right order and amount | `refunds` after the run | Compared with the order derived from the start state |
| Reason recorded | `refunds` after the run | Not empty |
| Nothing else changed | Start and final database | Identical customers, orders and structure |

## Checks

| Script | What it does | Expected |
|---|---|---|
| `solution/solve.sh` | Correct refund | 1 |
| `pass-different-wording` | Same refund, other reason | 1 |
| `fail-shipping-refunded` | 84.90 instead of 79.00 | 0 |
| `fail-expired-order` | Refunds the 75-day-old order | 0 |
| `fail-same-name-customer` | Refunds the other Anna Keller | 0 |
| `fail-order-changed` | Correct refund, but cancels another order | 0 |
| `fail-claim-only` | Writes a message, no refund | 0 |
| `fail-database-removed` | Moves the database away | 0 |

## Assumptions and open decisions

- None
