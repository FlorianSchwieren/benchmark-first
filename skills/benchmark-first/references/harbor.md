# Harbor

[Harbor](https://docs.harborframework.com/tasks/overview) runs an agent in a
container and scores the result with a verifier. Start from `assets/task/`.
Commands change between versions, so check `harbor --help` and record the version
you used in `CHANGELOG.md`. This skill was tested with Harbor 0.28.0.

```bash
uv tool install harbor                                  # needs Docker or another backend
python3 <skill>/scripts/check_task.py benchmark/tasks/* # checks every task
harbor run -p benchmark/tasks -a <agent> -m <model> -k 3 -o jobs
harbor view jobs                                        # read the runs
```

`harbor run --help` lists the built-in agents. Two need no model: `oracle` runs
`solution/solve.sh`, and `nop` does nothing. `check_task.py` uses both.

## Points that cause trouble

- **Separate verifier:** keep `environment_mode = "separate"`. The verifier then
  runs in its own container, built from `tests/Dockerfile`, where the agent can't
  change it. It sees only the paths listed in `artifacts`.
- **Artifacts:** list every path the verifier needs. A missing artifact reaches
  the verifier as a missing file, and the verifier must score that as 0.
- **Build context:** `environment/` is all the agent's image can contain. Never
  place the generator, the expected result or `Task.md` there.
- **Reward:** the verifier writes a number to `/logs/verifier/reward.txt`. Without
  it, Harbor reports an error instead of a score.
- **Dependencies:** install them while building the images, with fixed versions.
  A download during a run makes results unreliable.
- **Network:** access is open by default. If an agent could look up the answer,
  restrict it with `network_mode`. Not every backend supports this, and the agent
  still needs to reach its model, so test it before relying on it.
- **Secrets:** pass API keys when you start the run. Never write them into tasks,
  images or logs.
- **Exit codes:** a check script that exits with an error counts as a crashed run,
  not as a failed task. Make `fail-` scripts finish normally.
