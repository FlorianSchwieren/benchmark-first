# Brief: refund desk

**Status:** Approved (example)

## Purpose

- B1 [stated] Support staff resolve refund requests that arrive by email.

## Jobs

| Job | Started by | Correct result | Costly mistakes |
|---|---|---|---|
| Resolve a refund request | Customer email | The right refund exists and nothing else changed | Wrong customer, wrong amount, refund after the deadline |

## Systems and permissions

| System | May read | May change | Must never change |
|---|---|---|---|
| Shop database | Customers, orders, refunds | Refunds | Customers, orders |

## Rules and limits

- B2 [document] Damaged items can be refunded within 30 days of delivery. (policy.md)
- B3 [document] The item price is refunded, shipping is not. (policy.md)
- B4 [document] One refund is one row in `refunds`, with a short reason. (policy.md)
- B5 [stated] Customers are identified by email address. Names are not unique.

## Where different results are equally valid

- B6 [stated] Any wording of the refund reason is fine.

## Open questions

- B7 [open] Who may approve a refund after the deadline? No task depends on this yet.
