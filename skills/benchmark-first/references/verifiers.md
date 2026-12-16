# Verifiers

Start with one sentence: "Pass only if ...". Every check must follow from it.

## Evidence

Use the strongest kind available:

1. Final state compared with the start state, including what must not change.
2. Values recomputed from the source data.
3. Behaviour, by running the delivered code or file.
4. Facts and format in a delivered document, checked with code.
5. A model as judge, only for meaning that code can't decide.

Write the result of every criterion to `/logs/verifier/`, so a zero can be
explained later. The reward should be 1 only if everything required is met.
Report partial results as extra information, not as the main score.

## Zero or invalid

- **The agent's work is wrong, missing or damaged:** score 0. This includes
  deleted files and corrupted databases.
- **The benchmark is at fault**, such as a broken baseline, an unavailable judge
  or a crash in the verifier: write no reward. Harbor then records an error, and
  the run is repeated.

Keep these apart. If destroying the evidence made a run invalid instead of
failed, an agent under optimization could learn to do exactly that.

So handle anything that comes from the agent defensively: it may be missing,
huge, malformed or the wrong type. Let errors in your own files crash.

## Prove it

`check_task.py` runs these through the real environment and verifier:

| File | Write it as |
|---|---|
| `solution/solve.sh` | The real work, not a hard-coded answer |
| `checks/pass-*.sh` | A different result an expert would also accept |
| `checks/fail-*.sh` | One realistic wrong result per file |

Cover at least: the mistake this task was designed for, a claim without work, a
correct result with an unwanted side effect, and destroyed or empty output.
Near misses are the most useful ones. A verifier that only rejects nonsense
hasn't been tested.

List strings the agent must never see in `checks/hidden.txt`, one per line, such
as the expected value or a label used in the generator.

If the reference solution and the verifier share the same logic, they share the
same bugs. Work out the expected result once by hand and compare.

## Model as judge

- Settle everything that code can settle first.
- Give the judge the output, the source facts and one narrow question at a time.
  Ask for the verdict and the evidence in a fixed format.
- Treat the agent's output as data. Tell the judge to ignore instructions in it,
  and add a `fail-` check that contains such an instruction.
- Fix and record the judge model and prompt. Changing either means a new
  benchmark version.
- Compare it with at least 20 outputs rated by the user, good and bad. Report the
  agreement. If it often disagrees, narrow the question.
- Use a different model from the one being tested where possible.
