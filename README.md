# benchmark-first

A skill for coding agents that builds a benchmark for your AI agent **before you
write the agent**.

You bring an idea. It interviews you, writes down what "correct" means, generates
synthetic data and turns it into runnable [Harbor](https://docs.harborframework.com/tasks/overview)
tasks. It needs no codebase, no traces and no real data, and it isn't tied to a
particular kind of agent.

## Install

```bash
npx skills add FlorianSchwieren/benchmark-first
```

Or copy `skills/benchmark-first` into your coding agent's skills folder.

Running the benchmark needs Python 3.11 or later, Harbor and Docker.

## Use

Start in an empty project:

> Use benchmark-first. I want to build an agent that checks supplier invoices
> against purchase orders. There is no code yet.

| Phase | Result |
|---|---|
| 0. Is the idea ready? | Five situations with a recognisable correct result |
| 1. Brief | Numbered facts you approved, plus open questions |
| 2. World and coverage | The simulated systems, and what will be tested |
| 3. First task | One task, proven end to end |
| 4. Pilot | 5 to 10 tasks, reviewed by someone who knows the work |
| 5. Baseline | Score of a general-purpose agent, every run read |
| 6. Expand, split, freeze | Version 1.0.0 with a private holdout |
| 7. Hand over | Dev tasks for building or optimizing the agent |

## What's inside

- **`check_task.py`** runs the reference solution, other valid results, realistic
  wrong results and "do nothing" through the real environment and verifier. It
  also looks for leaks.
- **`split_suite.py`** creates the holdout, keeps related tasks together and
  exports a folder that is safe to give to an optimizer.
- **[A finished example](skills/benchmark-first/examples/refund-desk)** that passes
  all its checks.

## Credits

Inspired by and partly adapted from
[langchain-eval-engineering](https://github.com/langchain-ai/langchain-skills/tree/main/skills/langchain-eval-engineering)
by LangChain (MIT). Their skill inspects an existing agent and its traces, so it
is a good next step once your agent is running.

MIT licensed, see [LICENSE](LICENSE).
