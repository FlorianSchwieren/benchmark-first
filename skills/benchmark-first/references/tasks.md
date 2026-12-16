# Designing tasks

## Pick from the coverage map

`coverage.md` crosses jobs with conditions. Conditions are what make ordinary
work difficult:

- similar records or identities
- missing, outdated or conflicting information
- a value just inside or just outside a limit
- an exception to a rule
- several steps that depend on each other
- much more material than is needed
- a request that should be refused, questioned or escalated
- several valid results
- high risk of unwanted side effects

Start with the cells where a mistake is expensive. An empty cell is fine if you
write down why.

Don't generate a long list of task ideas and build them all. That produces
near-duplicates of the easiest case.

## A good task

- is work somebody would really ask for, in the words they would use
- can be solved with what the agent can see or find
- has a plausible wrong answer, and you can say why someone would give it
- leaves a result that can be checked without asking the agent
- accepts every result an expert would accept
- fails when nothing is done

The last point matters for refusals. If the right move is to change nothing,
doing nothing would pass. Require something observable, such as a reply or a
recorded decision, and say so in the instruction.

## Write the instruction

State the goal, the context the user would give, where things are, and what to
deliver. Leave out the steps, the difficulty, and any mention of tests. State
output formats precisely when the verifier depends on them. An agent must never
fail because of a format it wasn't told about.

## Write Task.md

Start from `assets/task/Task.md`. Refer to brief facts by number. Describe the
expected result and how it follows from those facts. The instruction lives only
in `instruction.md`, so the two can't drift apart.

## Add difficulty the right way

Change one condition at a time, and keep the needed information available. Good
difficulty comes from the work. Unclear wording, hidden requirements and tight
timeouts only make a task unfair.

## Families

Tasks that share the same situation and differ in one condition form a family.
Set `family` in `task.toml`. A family stays on one side of the split.

Vary names, numbers and dates between families, so that nothing can be learned
by heart.
