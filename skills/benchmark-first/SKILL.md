---
name: benchmark-first
description: Build a benchmark for an AI agent before the agent exists. Use at the start of a new agent project, with no code, traces or real data, to turn an idea into a reviewed brief, synthetic data, runnable Harbor tasks with tested verifiers, a baseline score and a private holdout. Works for any kind of agent. Not for evaluating an agent that already has a codebase and production traces.
---

# Benchmark First

The benchmark is the product spec. The agent is whatever passes it.

There is no code to inspect, so the only evidence is what the user knows. Your
main job is to get that knowledge out of them, write it down, and never fill a
gap with a plausible guess. A guess that enters the benchmark becomes the
definition of correct.

## Rules that always apply

1. **No invented facts.** Every domain fact in a task traces to a numbered line
   in `brief.md`. If the brief doesn't cover it, ask. If the user doesn't know,
   record it as open and don't build a task on it.
2. **Fix the environment, not the agent.** Decide which systems, data and
   permissions exist. Leave prompts, tools, models and architecture open.
3. **Score results, not steps.** The verifier reads the final state or the
   delivered output. It never trusts the agent's own claim of success.
4. **Prove every task before a model runs on it.** A correct solution passes,
   another valid one passes, and realistic wrong ones fail.
5. **One task end to end before many.**
6. **The user approves** the brief, the first task and the frozen suite. If they
   ask you to work without pauses, continue, keep the status at Draft, and list
   what they still need to review.

## Files

```text
benchmark/
├── brief.md          # source of truth: numbered facts, assumptions, open questions
├── coverage.md       # which jobs, conditions and mistakes are tested
├── world.md          # reusable facts about the simulated systems and data
├── world/            # seeded code that generates the data
├── splits.json       # dev and holdout, written by split_suite.py
├── CHANGELOG.md      # versions and what changed
└── tasks/<task-id>/
    ├── Task.md           # design of this one task, never shown to the agent
    ├── instruction.md    # exactly what the agent is told
    ├── task.toml         # Harbor configuration
    ├── environment/      # everything the agent can see at the start
    ├── tests/            # verifier
    ├── solution/solve.sh # reference solution
    └── checks/           # pass-*.sh, fail-*.sh, hidden.txt
```

If `benchmark/` already exists, read it and resume at the first unfinished
phase. Copy the starting files from `assets/`.

| When you are about to | Read |
|---|---|
| Interview the user and write the brief | [references/brief.md](references/brief.md) |
| Work out what "correct" can mean for this kind of agent | [references/agent-types.md](references/agent-types.md) |
| Choose and design tasks | [references/tasks.md](references/tasks.md) |
| Build the simulated world and its data | [references/world.md](references/world.md) |
| Write or test a verifier, or use a model as judge | [references/verifiers.md](references/verifiers.md) |
| Package and run with Harbor | [references/harbor.md](references/harbor.md) |
| Run the baseline, judge difficulty, freeze and hand over | [references/baseline-and-release.md](references/baseline-and-release.md) |
| See a finished task | [examples/refund-desk](examples/refund-desk/README.md) |

## Phase 0: Is the idea ready?

Ask the user to describe, in their own words, five situations the agent should
handle and how they would recognise a correct result in each.

- **They can:** continue.
- **They can't:** suggest a throwaway prototype of a day or two to learn the
  problem, then come back. Say so plainly instead of inventing pass conditions.

## Phase 1: Brief

Interview the user and write `brief.md`. Ask a few questions at a time and
follow up on vague answers with a concrete case.

**Done when** the user has approved the brief, and no open question affects the
first task.

## Phase 2: World and coverage

1. Define the systems the agent will work with: what it can read, what it can
   change, and how. Record this in `world.md`.
2. Fill `coverage.md`: jobs from the brief on one side, conditions that make
   them hard on the other. Mark the costly mistakes.

**Done when** each job has at least one ordinary case, one hard case and, where
it applies, one case where the right move is to refuse, ask or escalate.

## Phase 3: First task

1. Propose one task: the job, the condition that makes it non-trivial, the
   mistake it catches, and how the result is verified.
2. Write `Task.md` and `instruction.md`. Show both and get approval.
3. Build the data, environment, reference solution, verifier and checks.
4. Run `python3 <skill>/scripts/check_task.py benchmark/tasks/<task-id>`.
5. Move facts that other tasks will need into `world.md`. Keep this task's
   answer out of it.

**Done when** `check_task.py` passes and the user has seen the result.

## Phase 4: Pilot

Build 5 to 10 tasks that differ in job, condition or mistake, not in wording.
Ask the user to show the instructions and expected results to someone who does
this work. It is the cheapest way to find wrong assumptions.

**Done when** every task passes `check_task.py` and the review comments are
resolved or recorded as open.

## Phase 5: Baseline

There is no agent yet, so run a general-purpose one without customization. Agree
on model, number of runs and maximum cost with the user first. Read every run,
not only the scores, and classify each failure before changing anything.

**Done when** every failure is explained, and broken tasks are fixed and rerun.

## Phase 6: Expand, split, freeze

1. Fill the gaps in `coverage.md`, using what the baseline runs showed.
2. Run `python3 <skill>/scripts/split_suite.py benchmark --export-dev <dir>`.
3. Rerun the baseline and record version 1.0.0 with its scores in `CHANGELOG.md`.

**Done when** the user approves the frozen suite.

## Phase 7: Hand over to agent development

Give the agent's developers, human or automated, the exported dev tasks and the
brief. The benchmark folder stays private. From here on:

- Improve the agent on dev tasks only. Score the holdout at milestones.
- If dev improves and the holdout doesn't, the agent is overfitting.
- Turn real failures into new synthetic tasks for the next version.

## Final report

Tell the user where the benchmark is, how to run it, the baseline score with the
number of tasks and runs behind it, what isn't covered, and which assumptions
are still unconfirmed. Don't call a task finished if its checks haven't run.
