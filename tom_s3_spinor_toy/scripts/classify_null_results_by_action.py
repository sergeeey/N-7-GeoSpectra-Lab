"""Group the rows of null_results/INDEX.md by what each negative result depends on.

Reading-level labels (from the index rows' own scope text, a few checked against decision files):
  T  topology, representation theory, index or gauge equivalence of stated data (G37 is mixed:
     dimension and Euler-number reasons beside a tadpole condition; kept under A)
  O  a chosen Dirac operator or connection
  A  a chosen action, functional, potential, field equation or fermion mass term
  C  declared field content, with or without anomaly conditions
  R  retraction, correction, summary or test-design entry (no physics exclusion of its own)
The script checks that every index row has exactly one label and prints the table.
"""

import re
import sys
from pathlib import Path

LABELS = {
    "T": "G27 G30 G33-A1 G34-D1 G34-A2 G34-B3 G35-C1 G36-K1 G39-B1 G40-B2 G43-B5 G44-B1 G45-B2 G46 G48 "
    "GAP-4 G102 S-T-cand Round118-STRONG-reading Round117-L5Reconciliation C125-GaugeEquivalence "
    "C173-P4Items23ImpossibleByG44 C191-P5PostulatePairingFails Round81-ChiralityGrading",
    "O": "G31-S³ G49 Round114-AHL2023 C107-MeierKostant C121-EtaInvariant C138-ReducedEtaInvariant "
    "C141-GradedBranchingFloor C145-TwistedNotKostant C154-RatioLawForcedNotDiscovered "
    "C194-HopfFrameCandidateReproducesK1 C198-KernelLineFixedAcrossTorsionFamily "
    "Round121-Agricola2002 C136-P14",
    "A": "G37-S1 G38-S2 G41-B3 G42-B4 G51 G85B G86A G86B G103-UV G104 G90-UVCompletion ModFlav "
    "C124-ParentInvariant C134-ECSKTorsion C137-P3Condensate C207-ECSKVacuumEOMViolated "
    "C252-13dChiralityRepair C259-ConsistentReductionSelector C261-StabilitySelector",
    "C": "C254-14dSingleWeylParent Round61-BL Round97-SU4Exhaustiveness",
    "R": "R45-Leibniz META-C1 C214-TorsionRicciBridgeFormulaFactorOf2 "
    "C216-KNRouteMismatchPlusCastellaniAnomaly C152-Term2VanishingWasArtifact "
    "C159-ParityEscapeFound G47",
}
# index ids that carry non-ASCII suffixes are matched by their ASCII prefix
PREFIXES = {"G27": "G27-", "G30": "G30-"}


def index_ids(path: Path) -> list[str]:
    ids = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## Scope of closure"):
            break
        m = re.match(r"^\| ([^|]+?) \| ", line)
        if m and m.group(1) != "ID":
            ids.append(m.group(1))
    return ids


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    ids = index_ids(root / "null_results" / "INDEX.md")
    table = {name: label for label, names in LABELS.items() for name in names.split()}
    assigned: dict[str, str] = {}
    for row in ids:
        hits = [
            label
            for name, label in table.items()
            if row == name or (name in PREFIXES and row.startswith(PREFIXES[name]))
        ]
        if len(hits) == 1:
            assigned[row] = hits[0]
    missing = [row for row in ids if row not in assigned]
    unused = [
        name
        for name in table
        if not any(r == name or (name in PREFIXES and r.startswith(PREFIXES[name])) for r in ids)
    ]
    for label in LABELS:
        rows = [r for r, v in assigned.items() if v == label]
        print(f"{label} ({len(rows)}): {', '.join(rows)}")
    print(f"index rows {len(ids)}, labelled {len(assigned)}, unlabelled {missing}, unused {unused}")
    ok = not missing and not unused and len(set(ids)) == len(ids)
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
