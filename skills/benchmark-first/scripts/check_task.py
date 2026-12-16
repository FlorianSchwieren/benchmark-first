#!/usr/bin/env python3
"""Check that a Harbor task measures what it claims to, before any model runs on it.

    python3 check_task.py <task-dir> [<task-dir> ...] [--static] [--keep-jobs DIR]

Static checks: required files, leftover placeholders, leaked strings, verifier
isolation, approval status, and `harbor lint`.

Live checks: runs each path below through the real environment and verifier.

    solution/solve.sh     must score 1
    checks/pass-*.sh      must score 1   (other valid results)
    checks/fail-*.sh      must score 0   (wrong results, shortcuts, side effects)
    doing nothing         must score 0

Each check script replaces solve.sh in a temporary copy of the task, so it can do
anything an agent could do. A run that ends without a reward always counts as a
problem. Needs Harbor on PATH and a working container runtime for the live checks.

Exit code: 0 if every check passed, 1 otherwise.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

REQUIRED = ["Task.md", "task.toml", "instruction.md", "tests/test.sh", "solution/solve.sh"]
PRIVATE_NAMES = {"Task.md", "solve.sh", "test.sh", "hidden.txt"}
PLACEHOLDER = re.compile(r"\{\{[A-Z_ ]+\}\}")


def static_checks(task: Path) -> tuple[list[str], list[str]]:
    problems, warnings = [], []
    for name in REQUIRED:
        if not (task / name).is_file():
            problems.append(f"missing {name}")
    env = task / "environment"
    if not any((env / n).is_file() for n in ("Dockerfile", "docker-compose.yaml")):
        problems.append("missing environment/Dockerfile or environment/docker-compose.yaml")
    if problems:
        return problems, warnings

    for path in [task / n for n in REQUIRED] + sorted(task.glob("checks/*.sh")) + sorted(task.glob("tests/*.py")):
        if PLACEHOLDER.search(path.read_text()):
            problems.append(f"unfilled placeholder in {path.relative_to(task)}")
    if not (task / "instruction.md").read_text().strip():
        problems.append("instruction.md is empty")

    config = tomllib.loads((task / "task.toml").read_text())
    if config.get("verifier", {}).get("environment_mode") != "separate":
        problems.append('set environment_mode = "separate" under [verifier], so the agent cannot alter the verifier')
    if not config.get("metadata", {}).get("family"):
        warnings.append("no [metadata] family, so split_suite.py will treat this task as its own family")

    checks = task / "checks"
    if not list(checks.glob("pass-*.sh")):
        problems.append("no checks/pass-*.sh: add at least one other valid result")
    if len(list(checks.glob("fail-*.sh"))) < 3:
        problems.append("fewer than three checks/fail-*.sh: cover a wrong result, a shortcut and a side effect")

    # Anything the agent can see before it starts: the instruction and the environment.
    hidden_file = checks / "hidden.txt"
    hidden = [s.strip() for s in hidden_file.read_text().splitlines() if s.strip()] if hidden_file.is_file() else []
    if not hidden:
        warnings.append("no checks/hidden.txt: list strings the agent must never see, such as the expected answer")
    visible = [task / "instruction.md"] + [p for p in env.rglob("*") if p.is_file()]
    for path in visible:
        if path.name in PRIVATE_NAMES:
            problems.append(f"private file inside the environment: {path.relative_to(task)}")
        content = path.read_bytes().lower()
        for secret in hidden:
            if secret.lower().encode() in content:
                problems.append(f"hidden string {secret!r} is visible in {path.relative_to(task)}")

    if "**Status:** Approved" not in (task / "Task.md").read_text():
        warnings.append("Task.md is not marked Approved")
    return problems, warnings


def lint(task: Path) -> list[str]:
    run = subprocess.run(["harbor", "lint", str(task)], capture_output=True, text=True)
    return [] if run.returncode == 0 else ["harbor lint:\n" + (run.stdout + run.stderr).strip()]


def run_harbor(dataset: Path, agent: str, jobs: Path) -> dict[str, dict]:
    """Run every task in `dataset` once and return the trial results by task folder name."""
    run = subprocess.run(
        ["harbor", "run", "-p", str(dataset), "-a", agent, "-o", str(jobs), "--job-name", agent, "-y", "-q"],
        capture_output=True, text=True,
    )
    results = {}
    for path in (jobs / agent).glob("*/result.json"):
        data = json.loads(path.read_text())
        results[Path(data["task_id"]["path"]).name] = data
    if not results:
        sys.exit(f"Harbor produced no results:\n{(run.stdout + run.stderr)[-3000:]}")
    return results


def outcome(result: dict | None) -> str:
    """A reward, or the reason there is none. An exception wins over any reward."""
    if result is None:
        return "no result"
    error = result.get("exception_info")
    if error:
        return f"error: {error['exception_type']}"
    rewards = (result.get("verifier_result") or {}).get("rewards") or {}
    value = rewards.get("reward")
    return "no reward" if value is None else f"{value:g}"


def live_checks(task: Path, jobs: Path) -> list[str]:
    expected = {"solution": "1"}
    scripts = {"solution": task / "solution" / "solve.sh"}
    for script in sorted((task / "checks").glob("*.sh")):
        kind = script.stem.split("-")[0]
        if kind not in ("pass", "fail"):
            return [f"checks/{script.name}: the name must start with pass- or fail-"]
        expected[script.stem] = "1" if kind == "pass" else "0"
        scripts[script.stem] = script

    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        cases, nothing = Path(tmp) / "cases", Path(tmp) / "nothing"
        for name, script in scripts.items():
            copy = cases / name
            shutil.copytree(task, copy)
            shutil.copy(script, copy / "solution" / "solve.sh")
            toml = (copy / "task.toml").read_text()
            (copy / "task.toml").write_text(re.sub(r'(?m)^name = "(.*)"', rf'name = "\1--{name}"', toml, count=1))
        shutil.copytree(task, nothing / "do-nothing")
        results = run_harbor(cases, "oracle", jobs) | run_harbor(nothing, "nop", jobs)
    expected["do-nothing"] = "0"

    for name, want in expected.items():
        got = outcome(results.get(name))
        if got == want:
            print(f"  ok       {name}: {got}")
        else:
            problems.append(f"{name}: expected {want}, got {got}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tasks", nargs="+", type=Path)
    parser.add_argument("--static", action="store_true", help="skip the live checks")
    parser.add_argument("--keep-jobs", type=Path, help="keep Harbor's output in this folder")
    args = parser.parse_args()
    has_harbor = shutil.which("harbor") is not None
    if not has_harbor and not args.static:
        sys.exit("Harbor is not on PATH. Install it, or use --static.")

    failed = False
    for task in (t.resolve() for t in args.tasks):
        print(task.name)
        problems, warnings = static_checks(task)
        if has_harbor:
            problems += lint(task)
        elif not problems:
            warnings.append("harbor lint skipped: Harbor is not on PATH")
        if not problems and not args.static:
            if args.keep_jobs:
                jobs = args.keep_jobs.resolve() / task.name
                if jobs.exists():
                    sys.exit(f"{jobs} already exists. Choose another folder or remove it.")
                problems = live_checks(task, jobs)
            else:
                with tempfile.TemporaryDirectory() as tmp:
                    problems = live_checks(task, Path(tmp))
        for text in warnings:
            print(f"  warning: {text}")
        for text in problems:
            print(f"  problem: {text}")
        print(f"  {'FAILED' if problems else 'PASSED'}\n")
        failed |= bool(problems)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
