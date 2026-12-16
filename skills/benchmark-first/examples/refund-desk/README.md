# Example: refund desk

One finished task for an agent that handles refund requests in a small shop. The
shop and its policy are made up.

Read it in this order:

1. [brief.md](brief.md): what was known before anything was built
2. [Task.md](tasks/refund-similar-orders/Task.md): the design of the task
3. [instruction.md](tasks/refund-similar-orders/instruction.md): all the agent is told
4. [world/build.py](world/build.py): the data, with each trap named
5. [verify.py](tasks/refund-similar-orders/tests/verify.py): the verifier
6. [checks/](tasks/refund-similar-orders/checks): one valid and six wrong results

Rebuild the data and run all checks from this folder:

```bash
python3 world/build.py tasks/refund-similar-orders
python3 ../../scripts/check_task.py tasks/refund-similar-orders
```
