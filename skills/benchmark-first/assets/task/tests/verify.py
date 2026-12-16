"""Pass only if {{PASS_CONDITION}}

Problems with the agent's result score 0. Problems with our own files raise, so
the trial counts as invalid.
"""
import json
import sys
from pathlib import Path


def grade(result: Path) -> tuple[dict[str, bool], str]:
    # Load your own files here, outside the try block.
    try:
        content = result.read_text()
    except (OSError, UnicodeDecodeError) as error:
        return {"result_readable": False}, str(error)
    raise NotImplementedError("return one True or False per criterion, plus the evidence")


if __name__ == "__main__":
    out = Path(sys.argv[2])
    criteria, evidence = grade(Path(sys.argv[1]))
    out.mkdir(parents=True, exist_ok=True)
    (out / "criteria.json").write_text(json.dumps({"criteria": criteria, "evidence": evidence}, indent=2))
    (out / "reward.txt").write_text(str(int(all(criteria.values()))))
