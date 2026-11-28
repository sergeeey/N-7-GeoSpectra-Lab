"""C264, section 1: every committed version of the phase 4B result file. Read-only (git show).

Prints the label counts of each version, the cell table of the current one, and the curved-pair cells
of the first version, whose accuracy 1.0 with a mean distance below the threshold 4 is impossible
under the rule "different if distance > 4".
"""

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RESULT = "experiments/20260629-phase4b/phase4b_results.json"
SCRIPT = "experiments/phase4b_phase_diagram.py"


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    ).stdout


def main() -> None:
    print("commit order (result file and script):")
    print(git("log", "--format=%h %ad %s", "--date=iso", "--", RESULT, SCRIPT))
    commits = [
        c for c in reversed(git("log", "--format=%h", "--", RESULT).split()) if c
    ]
    versions = {c: json.loads(git("show", f"{c}:{RESULT}")) for c in commits}
    for commit, rows in versions.items():
        counts: dict[str, int] = {}
        for r in rows:
            counts[r["phase"]] = counts.get(r["phase"], 0) + 1
        print(f"{commit}: {len(rows)} cells, labels {counts}")
    first = versions[commits[0]]
    print(f"\nfirst version {commits[0]}, curved pair:")
    for r in first:
        if r["pair"] == "S3xS1_vs_S2xS2":
            flag = "  IMPOSSIBLE" if r["sd_acc"] == 1.0 and r["mean_sd"] < 4 else ""
            print(
                f"  W={r['W']:>2} sd_acc={r['sd_acc']:.3f} mean_sd={r['mean_sd']:.2f}{flag}"
            )
    print(f"\ncurrent version {commits[-1]}, all cells:")
    for r in versions[commits[-1]]:
        print(
            f"  {r['pair']:16s} W={r['W']:>2} sd_acc={r['sd_acc']:.2f} two={r['two_acc']} "
            f"mean_sd={r['mean_sd']:.2f} {r['phase']:11s} n={r['n_samples']}"
        )


if __name__ == "__main__":
    main()
