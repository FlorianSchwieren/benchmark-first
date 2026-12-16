# Baseline, freeze and handover

## Run the baseline

Use a general-purpose agent from Harbor with no extra instructions. Agree on
model, runs per task and maximum cost first. Three runs per task are a sensible
start, because results vary.

Read every run from start to finish and classify each failure:

| Cause | What to do |
|---|---|
| The agent could have solved it and didn't | Keep the task. This is what it is for. |
| Needed information wasn't available | Fix the environment or the instruction |
| A valid result was rejected | Fix the verifier and add a `pass-` check |
| Setup, timeout or judge failed | Fix it, rerun, don't count it |

Read the passes too. If the agent used a leak or a shortcut, close it and add a
`fail-` check.

## Interpret it

- **Nearly everything passes:** the tasks are too easy, or the user doesn't need a
  custom agent. Say both. The second is a useful result.
- **Nothing passes:** suspect the tasks first.
- **Mixed, with failures you can explain:** the benchmark can guide development.

A stronger model that scores lower than a weaker one is worth a closer look.

Don't delete a task just because every agent passes it. A few easy ones detect
regressions. Don't tune tasks until one particular model fails, either.

## Know the noise

With 20 tasks and a true pass rate of 50%, the standard error is about 11
percentage points. A difference of one or two tasks is not an improvement.
Report passes, tasks and runs, not just a percentage. Repeated runs show how
stable the agent is, but only more tasks tell you more about the work.

## Split

`split_suite.py` keeps families together, draws the holdout per job and never
moves a development task into the holdout later.

The exported dev tasks contain their verifiers, since they are needed to run
them. The holdout must stay where neither the developers nor an automated
optimizer can read it. A separate private repository is the safest choice.

## Freeze and version

Write in `CHANGELOG.md`: version, date, number of tasks, Harbor version, judge
model, baseline agent and scores.

- **Major:** scores aren't comparable with earlier ones, because tasks, verifiers,
  data or the judge changed.
- **Minor:** tasks were added. Report old and new tasks separately.
- **Patch:** no effect on scores.

Never change a task to improve an agent's score. Fix it only if it is wrong, and
then rescore earlier results.

## Hand over

Tell whoever builds the agent:

- **Fixed:** the instruction format, the environment and its interfaces, limits.
- **Open:** prompts, tools, models, memory, number of agents.
- **Start small:** begin with the simplest agent that could work, and add only
  what improves the dev score by more than the noise.
- **Holdout:** run it at milestones, by hand, and log each use. Report only the
  total. Looking into individual failures turns those tasks into dev tasks.
- **Automated optimizers:** give them the exported folder only, and read the best
  candidate's runs yourself. Optimizers are good at finding weak verifiers.

## Keep it honest

A synthetic benchmark measures the brief, not reality. Once real users exist,
compare their requests and the agent's failures with `coverage.md`, recreate what
is missing as synthetic tasks, and release a new version.
