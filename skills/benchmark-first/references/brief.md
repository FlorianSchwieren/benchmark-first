# Writing the brief

With no code or traces, `brief.md` is the only evidence. Start from
`assets/brief.md`.

## Interview

Ask two to four questions at a time. Start with the first three topics, since
the others depend on them.

| Topic | Ask | Why the benchmark needs it |
|---|---|---|
| Jobs | Who uses this, and what do they want done? | Task categories |
| Correct result | How would you check the work of a new colleague? | Verifiers |
| Costly mistakes | Which errors would hurt most? What goes wrong today? | Hard conditions |
| Input | What exactly starts the work? Show me a typical message or event. | Instructions |
| Systems | Where does the information live? What may be read or changed? | Environment |
| Rules | Which policies, limits and deadlines apply? | Expected results |
| Boundaries | When should it refuse, ask back or escalate? | Refusal tasks |
| Valid variation | Where could two experts give different, equally good results? | Fair scoring |
| Scale | How many records, how long, how messy? | Realistic data |
| Limits | Time, cost, privacy, languages? | Task configuration |
| Reviewer | Who does this work today and could check ten examples? | Pilot review |

When an answer is vague, don't ask for a definition. Offer a concrete case:

> "It should handle refunds correctly."
> A customer wants a refund 31 days after delivery, and the limit is 30. What
> should happen? Who decides on exceptions?

Two contrasting cases usually reveal more than one abstract question.

## Record facts with their source

```text
B7  [stated]    Damaged items can be refunded within 30 days of delivery.
B8  [document]  Shipping costs are not refunded. (policy PDF, section 4)
B9  [assumed]   Orders have exactly one item.
B10 [open]      Can support staff approve exceptions?
```

- **stated:** the user said it.
- **document:** it is in material the user supplied. Name the place.
- **assumed:** you proposed it and the user hasn't confirmed it.
- **open:** nobody knows yet.

Tasks may use stated and document facts. An assumed fact must be confirmed, or
listed in `Task.md` under assumptions. Never build a task on an open one.

General knowledge, such as how invoices usually look, may shape the data. It may
not decide what counts as correct unless the user confirms it.

## Before asking for approval

- Can you name the pass condition for each job?
- Is there at least one costly mistake per job?
- Does anything describe the agent's design rather than the work? Move it to
  "Ideas for the agent", where it can't influence a task.
