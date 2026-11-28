"""C264, section 3: what commit cb81e23 changed in two scripts, ignoring formatting. Read-only."""

import ast
import difflib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
COMMIT = "cb81e23"
PATHS = ("experiments/hard_negatives_suite.py", "experiments/phase4b_phase_diagram.py")


def normalised(rev: str, path: str) -> list[str]:
    source = subprocess.run(
        ["git", "show", f"{rev}:{path}"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    ).stdout
    return ast.unparse(ast.parse(source)).splitlines()


def main() -> None:
    for path in PATHS:
        before, after = normalised(f"{COMMIT}~1", path), normalised(COMMIT, path)
        changes = [
            line
            for line in difflib.unified_diff(before, after, lineterm="", n=0)
            if line[:1] in "+-" and line[:3] not in ("+++", "---")
        ]
        print(f"{path}: {len(changes)} changed lines after normalising formatting")
        for line in changes:
            print("   ", line[:160])


if __name__ == "__main__":
    main()
