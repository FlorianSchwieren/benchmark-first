# Building the world and its data

## Generate the truth first

1. Create entities, relationships, dates, permissions and edge cases with code
   and a fixed seed.
2. Derive everything the agent sees from that: database, files, messages.
3. Derive the expected result from the same start state plus the rules in the
   brief. Never ask a model for the expected result.

Commit the generated data with the task, so every run sees the same input.
Keep the generator in `benchmark/world/`, outside the agent's environment.

## Use a model only for language

Emails, notes and documents can be written by a model. Give it the facts to
include, the facts to leave out, the author's role and the length. Then check:

- Is every fact in the text allowed, and is every required one there?
- Do names, dates and amounts match the structured data? Check this with code.
- Does the text give away the answer or hint at the trap?
- Does it read differently from its neighbours?

Use a separate pass for the review, not the one that wrote the text.

## Make it realistic

Synthetic data is usually too clean. Ask the user which of these occur, and add
the ones that do: typos, missing fields, duplicates, inconsistent formats, mixed
languages, outdated copies, irrelevant attachments, unusual but valid values.

Include enough ordinary records that the answer isn't the only candidate. Every
trap needs a purpose you can name. Don't label it: no "decoy" in file names,
comments, IDs or ordering.

Never copy real personal or confidential data. If the user describes a real
case, keep its structure and replace all the content.

## Choose the interface

Pick the simplest interface that keeps the difficulty: files, a database, a
local HTTP service, an MCP server or a command-line tool. If the real system is
known, copy its operation names, fields, limits and error messages from its
documentation. If it isn't, keep the interface plain and note that in `world.md`.

Enforce permissions and rules in the simulated system only where the real one
would. Otherwise the environment prevents the mistake you want to detect.

Fix the date. Put "today" in the instruction or the environment, and never use
the real clock to decide what is correct.

## world.md

Record only what several tasks need: entities, operations, rules that point to
brief facts, how to generate and check data, and known differences from the real
systems. Never put a task's answer there.
