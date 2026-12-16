# What "correct" means for different agents

Find the closest rows. Many agents combine several. Use them to ask better
questions, not as a substitute for the brief.

| The agent | Simulate | Verify with | Typical shortcut or false pass |
|---|---|---|---|
| Changes records in a system | Database or API with start state | Difference between start and final state | Claims success, changes nothing, or changes too much |
| Analyses data | Files or tables with known properties | Recomputed figures, within a tolerance | Right number from a wrong filter that happens to match |
| Finds and answers from sources | Frozen document collection, including outdated and conflicting documents | Required facts present, each claim supported by a source | Answers from general knowledge and cites anything |
| Writes documents or content | Source facts and a request | Code for facts, format and limits, then a judge for meaning | Fluent text that omits or invents a fact |
| Extracts or classifies | Generated inputs with labels from the generator | Precision and recall per class, not just accuracy | Always predicts the common class |
| Writes or changes code | Repository at a fixed version | Hidden behaviour tests plus existing tests | Special-cases the visible tests |
| Holds a conversation | Simulated user with a goal, facts and limits | Final state, plus facts disclosed or withheld | The simulated user gives the answer away |
| Runs on events or a schedule | Event feed, clock, repeated and late events | Effects per event, including no effect | Acts twice on a repeated event |
| Operates a browser or desktop | Resettable application | Application state, not screenshots | Reaches the right page without finishing |
| Plans or schedules | Resources and constraints | Constraint checker plus a quality threshold | Valid but useless plan |
| Monitors or reviews | Cases with planted issues and clean cases | Found issues, and false alarms on clean cases | Flags everything |

## If correctness is partly a matter of taste

1. Split it. Facts, format and limits go to code. Only the rest needs judgement.
2. Prefer narrow yes-or-no questions: "Does the summary mention the missed
   deadline?" instead of "Is the summary good?"
3. Have the user rate at least 20 outputs, including bad ones, and check that the
   judge agrees with them. See [verifiers.md](verifiers.md).
4. If two experts would disagree, either accept both results or leave it out.
