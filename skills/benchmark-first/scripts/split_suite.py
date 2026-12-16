#!/usr/bin/env python3
"""Split a benchmark into dev and holdout tasks, and export the dev part.

    python3 split_suite.py <benchmark-dir> [--share 0.3] [--seed 1] [--export-dev DIR]

Reads [metadata] job and family from every tasks/*/task.toml.

- Tasks of one family always stay together. Variants of the same task on both
  sides would make the holdout meaningless.
- Holdout families are drawn per job, so both sides cover the same work. A job
  needs at least two families to appear on both sides.
- Earlier decisions in splits.json are kept. A family that was used for
  development never moves to the holdout.

--export-dev copies the dev tasks to a new folder without Task.md, checks/ and
solution/. Give that folder to whoever, or whatever, improves the agent, and keep
the benchmark folder itself out of reach.
"""
import argparse
import json
import random
import shutil
import sys
import tomllib
from collections import defaultdict
from pathlib import Path

PRIVATE = shutil.ignore_patterns("Task.md", "checks", "solution")


def load(tasks_dir: Path) -> dict[str, dict[str, list[str]]]:
    """Return {job: {family: [task, ...]}}."""
    jobs: dict = defaultdict(lambda: defaultdict(list))
    owner: dict[str, str] = {}
    for toml in sorted(tasks_dir.glob("*/task.toml")):
        meta = tomllib.loads(toml.read_text()).get("metadata", {})
        task = toml.parent.name
        job, family = meta.get("job", "unspecified"), meta.get("family", task)
        if owner.setdefault(family, job) != job:
            sys.exit(f"family {family!r} is used by two jobs: {owner[family]!r} and {job!r}")
        jobs[job][family].append(task)
    return jobs


def assign(jobs: dict, known: dict[str, str], share: float, seed: int) -> dict[str, str]:
    split = dict(known)
    for job in sorted(jobs):
        families = jobs[job]
        target = share * sum(len(tasks) for tasks in families.values())
        held = sum(len(tasks) for f, tasks in families.items() if split.get(f) == "holdout")
        new = sorted(f for f in families if f not in split)
        random.Random(f"{seed}:{job}").shuffle(new)
        for family in new:
            others = [f for f in families if f != family]
            dev_remains = any(split.get(f, "dev") == "dev" for f in others)
            size = len(families[family])
            wanted = held == 0 or held + size / 2 <= target
            if share > 0 and dev_remains and wanted:
                split[family] = "holdout"
                held += size
            else:
                split[family] = "dev"
    return split


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("benchmark", type=Path)
    parser.add_argument("--share", type=float, default=0.3, help="target share of holdout tasks (default 0.3)")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--export-dev", type=Path, metavar="DIR", help="copy dev tasks to this new folder")
    args = parser.parse_args()
    if not 0 <= args.share < 1:
        sys.exit("--share must be at least 0 and below 1")

    jobs = load(args.benchmark / "tasks")
    if not jobs:
        sys.exit(f"no tasks found in {args.benchmark / 'tasks'}")
    if args.export_dev and args.export_dev.exists():
        sys.exit(f"{args.export_dev} already exists. Choose a new folder.")

    manifest = args.benchmark / "splits.json"
    known = json.loads(manifest.read_text())["families"] if manifest.is_file() else {}
    split = assign(jobs, known, args.share, args.seed)
    tasks = {t: split[f] for families in jobs.values() for f, ts in families.items() for t in ts}
    manifest.write_text(json.dumps(
        {"families": dict(sorted(split.items())), "tasks": dict(sorted(tasks.items()))}, indent=2) + "\n")

    for job in sorted(jobs):
        counts = {"dev": 0, "holdout": 0}
        for family, names in jobs[job].items():
            counts[split[family]] += len(names)
        note = "" if all(counts.values()) else "   <- only on one side"
        print(f"{job}: {counts['dev']} dev, {counts['holdout']} holdout{note}")
    print(f"total: {sum(v == 'dev' for v in tasks.values())} dev, {sum(v == 'holdout' for v in tasks.values())} holdout")

    if args.export_dev:
        for task, side in tasks.items():
            if side == "dev":
                shutil.copytree(args.benchmark / "tasks" / task, args.export_dev / task, ignore=PRIVATE)
        print(f"dev tasks copied to {args.export_dev}")


if __name__ == "__main__":
    main()
