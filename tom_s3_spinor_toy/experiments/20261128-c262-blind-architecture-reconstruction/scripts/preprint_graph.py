"""C262: dependency graph of the preprint's headline statements, as data.

Edge kinds: "uses" (a premise of the derivation) and "chosen" (the parent is the reason the node was
selected). A node may "contain" target values: the premise already includes them.

For each headline statement asserting target values the script reports
  EXPLICIT        an asserted value is contained in a node reachable through "uses" edges only
  TARGET-SELECTED otherwise, an asserted value is reachable through a path with a "chosen" edge
  NO-PATH-TO-ASSERTED-TARGET  neither (this is not a clean bill: see the other premises)
and it lists premises used with incompatible values. A sensitivity pass drops every "chosen" edge
(selections are then unmotivated postulates) and lists what no longer descends from a target.
The classification is a
mechanical consequence of the data; the data (types, edges, sources) are reading judgements.
"""

import sys

# id: (kind, source, {parent: edge}, contains)
NODES: dict[str, tuple[str, str, dict[str, str], set[str]]] = {}


def node(name: str, kind: str, source: str, parents=None, contains=()) -> None:
    NODES[name] = (kind, source, parents or {}, set(contains))


TARGETS = [
    "T_gauge",
    "T_content",
    "T_charges",
    "T_three",
    "T_chirality",
    "T_algebra",
    "T_coupling",
]
for t in TARGETS:
    node(t, "target", "observation", contains=[t])

node("A_product", "axiom", "preprint.tex:183-197")
node("A_dirac", "axiom", "preprint.tex:292-294")
node("H_spinconn", "hypothesis", "preprint.tex:1459-1461", {"T_gauge": "chosen"})
node("H_space", "hypothesis", "preprint.tex:190-198", {"T_gauge": "chosen"})
node("H_round", "hypothesis", "preprint.tex:193-195", {"T_gauge": "chosen"})
node("H_nk", "hypothesis", "preprint.tex:199-204", {"T_content": "chosen"})
node(
    "H_class",
    "hypothesis",
    "preprint.tex:628-630 (homogeneous nearly Kahler six-manifolds)",
)
node("H_spectral", "hypothesis", "preprint.tex:375-377")
node(
    "C_s3four", "choice", "G6 docstring; preprint.tex:292-297", {"T_content": "chosen"}
)
node(
    "C_blname",
    "choice",
    "G6 bl_charge: su(3) + u(1) chosen inside su(4); overall scale a convention",
    {"T_charges": "chosen"},
)
node(
    "C_ycoef",
    "choice",
    "preprint.tex:299-302: coefficient in Y = T3R + (B-L)/2; anomalies allow any value (check C6)",
    {"T_charges": "uses"},
    ["T_charges"],
)
node(
    "C_algebra",
    "choice",
    "preprint.tex:348-352 (reconstructed to match)",
    {"T_algebra": "uses"},
    ["T_algebra"],
)
node(
    "C_orient",
    "choice",
    "preprint.tex:918-925 (orientation matched to the observed chirality)",
    {"T_chirality": "uses"},
    ["T_chirality"],
)
node(
    "C_units",
    "choice",
    "G29 (equal unit radii: a unit convention; no evidence it was picked in order to match)",
)
node(
    "C_unify",
    "choice",
    "preprint.tex:1102-1105 (trajectory fixed by imposing g2 = g3, from G28)",
)
node("C_trace", "choice", "G28 decision caveat 1 (trace normalisation)")
node(
    "C_smratio",
    "choice",
    "preprint.tex:1064-1065; G29 table, G51 claim (rho3/rho6^2 = 0.986 computed from the observed M_Z ratio)",
    {"T_coupling": "uses"},
    ["T_coupling"],
)
node(
    "H_kk",
    "hidden",
    "preprint.tex:262-267 needs mixed-index connection components; they vanish on the product "
    "ansatz (188-189) and no action for them is stated (cf. 1452-1456)",
)
node("R_twist", "repair", "preprint.tex:1464-1466", {"T_chirality": "chosen"})
node(
    "R_three",
    "repair",
    "preprint.tex:523-557, 613-616 (three channels, Spin(8) postulate)",
    {"T_three": "chosen"},
    ["T_three"],
)
node(
    "R_nthree",
    "repair",
    "preprint.tex:643-645 (N=3 used to require chi=2)",
    {"T_three": "uses"},
    ["T_three"],
)
node(
    "R_potential",
    "repair",
    "preprint.tex:998-1012 (potential ansatz; exponent set by dim S^6)",
    {"H_space": "uses"},
)
node(
    "R_rhostar",
    "repair",
    "preprint.tex:1052-1055; C219 (fit artifact)",
    {"H_space": "uses"},
)

node(
    "S_gauge",
    "derived",
    "preprint.tex:276-287",
    {
        "A_product": "uses",
        "H_space": "uses",
        "H_spinconn": "uses",
        "H_round": "uses",
        "H_kk": "uses",
    },
)
node(
    "S_content",
    "derived",
    "preprint.tex:292-299; G6",
    {
        "A_dirac": "uses",
        "H_space": "uses",
        "C_s3four": "uses",
        "C_blname": "uses",
        "C_ycoef": "uses",
    },
)
node("S_anomaly", "derived", "preprint.tex:314-324; G12", {"S_content": "uses"})
node(
    "S_algebra",
    "derived",
    "preprint.tex:343-352",
    {"S_content": "uses", "C_algebra": "uses"},
)
node("S_higgs", "derived", "preprint.tex:368-370", {"S_algebra": "uses"})
node(
    "S_bl",
    "derived",
    "preprint.tex:279-287; G6",
    {"C_blname": "uses", "S_gauge": "uses"},
)
node(
    "S_index",
    "derived",
    "preprint.tex:486-521",
    {"A_dirac": "uses", "H_nk": "uses", "R_twist": "uses"},
)
node(
    "S_three", "derived", "preprint.tex:526-557", {"S_index": "uses", "R_three": "uses"}
)
node(
    "S_unique",
    "derived",
    "preprint.tex:621-645",
    {"H_class": "uses", "R_three": "uses", "R_nthree": "uses", "S_index": "uses"},
)
node("S_kernel", "derived", "preprint.tex:724-892", {"S_index": "uses", "H_nk": "uses"})
node(
    "S_chirality",
    "derived",
    "preprint.tex:894-925",
    {"S_kernel": "uses", "C_orient": "uses"},
)
node(
    "S_yukawa",
    "derived",
    "preprint.tex:956-984",
    {"S_kernel": "uses", "R_three": "uses"},
)
node(
    "S_nozeromode",
    "derived",
    "preprint.tex:1468-1494 (KT-8)",
    {"A_dirac": "uses", "H_space": "uses", "H_round": "uses"},
)
node(
    "S_singlet",
    "derived",
    "rounds 92 and 107 (zero mode is an SU(4) singlet)",
    {"S_kernel": "uses", "H_space": "uses"},
)
node(
    "S_coupling",
    "derived",
    "preprint.tex:375-389; G28, G29",
    {"H_spectral": "uses", "H_space": "uses", "C_units": "uses", "C_trace": "uses"},
)
node(
    "S_weinberg",
    "derived",
    "preprint.tex:418-444",
    {"S_coupling": "uses", "S_bl": "uses", "C_ycoef": "uses"},
)
node(
    "S_path",
    "derived",
    "preprint.tex:1098-1107 (trajectory fixed by a coupling condition)",
    {"S_coupling": "uses", "C_unify": "uses"},
)
node(
    "S_lambda",
    "derived",
    "preprint.tex:1084-1170",
    {"S_path": "uses", "R_potential": "uses"},
)
node(
    "S_mmod",
    "derived",
    "preprint.tex:1060-1068 (moduli mass ratio)",
    {"S_radius": "uses", "C_smratio": "uses"},
)
node("S_kappa", "derived", "preprint.tex:1021-1043", {"R_potential": "uses"})
node(
    "S_radius",
    "derived",
    "preprint.tex:1052-1059",
    {"S_kappa": "uses", "R_rhostar": "uses"},
)

ASSERTS = {
    "S_gauge": ["T_gauge"],
    "S_content": ["T_content", "T_charges"],
    "S_anomaly": ["T_charges"],
    "S_algebra": ["T_algebra"],
    "S_higgs": ["T_algebra"],
    "S_bl": ["T_charges"],
    "S_index": [],
    "S_three": ["T_three"],
    "S_unique": ["T_three", "T_content"],
    "S_kernel": [],
    "S_chirality": ["T_chirality"],
    "S_yukawa": [],
    "S_nozeromode": [],
    "S_singlet": [],
    "S_coupling": ["T_coupling"],
    "S_weinberg": ["T_coupling"],
    "S_path": [],
    "S_lambda": [],
    "S_kappa": [],
    "S_radius": [],
    "S_mmod": [],
}

# premise: {value: statements that rely on it}
PREMISES = {
    "relation between the two radii": {
        "rho3 = rho6 = 1, headline coupling (preprint 380-387)": ["S_coupling"],
        "rho3^3 = (16 pi/15) rho6^6, called physical (preprint 1102-1105)": [
            "S_path",
            "S_lambda",
        ],
    },
    "meaning of the symbol C": {
        "C = g2^2/g3^2 (preprint 1002)": ["S_radius"],
        "C = rho3^3/rho6^6 (preprint 1028)": ["S_kappa"],
        "C = 1 at equal radii, C_SM = 0.986, i.e. rho3/rho6^2 (preprint 1064-1068)": [
            "S_mmod"
        ],
    },
    "which volume sets g2": {
        "g2^2 proportional to 1/Vol(S3) (preprint 376-379)": ["S_coupling"],
        "g2^2 proportional to 1/Vol(S6) (G28; preprint eq. 385)": [
            "S_coupling",
            "S_path",
        ],
    },
    "hypercharge coupling used for the Weinberg angle": {
        "SU(5) normalisation, sin^2 = 3/8 (preprint 328-334)": ["S_coupling"],
        "mixing formula, sin^2 = 0.455 (preprint 420-428)": ["S_weinberg"],
    },
    "origin of the gauge fields": {
        "isometry Kaluza-Klein fields (preprint 262-279)": ["S_gauge"],
        "fluctuations of the internal Dirac operator (preprint 375-379; G28)": [
            "S_coupling"
        ],
    },
    "spinor components counted on the S3 factor": {
        "4 (G6, content table)": ["S_content"],
        "2 (G28 script line 31, coupling ratio)": ["S_coupling"],
    },
    "status of B-L among the symmetries": {
        "isometry group SO(4) x SO(7) is the gauge source (preprint 278-279)": [
            "S_gauge"
        ],
        "B-L is not an isometry generator (preprint 282-285)": ["S_bl"],
    },
    "object counted as one generation": {
        "32-state fibre table with colour triplets (preprint 292-299)": ["S_content"],
        "index-one zero mode, an SU(4) singlet (rounds 92, 107)": [
            "S_three",
            "S_singlet",
        ],
    },
}


def reach(start: str, only_uses: bool, seen: set[str] | None = None) -> set[str]:
    seen = set() if seen is None else seen
    for parent, edge in NODES[start][2].items():
        if (not only_uses or edge == "uses") and parent not in seen:
            seen.add(parent)
            reach(parent, only_uses, seen)
    return seen


def has_cycle() -> bool:
    return any(name in reach(name, False) for name in NODES)


def classify(name: str) -> str:
    wanted = set(ASSERTS[name])
    if not wanted:
        paths = reach(name, False) & set(TARGETS)
        return "NO-ASSERTED-TARGET" + (" (target-selected premises)" if paths else "")
    contained = set().union(*[NODES[p][3] for p in reach(name, True) | {name}])
    if wanted & contained:
        return "EXPLICIT"
    if wanted & reach(name, False):
        return "TARGET-SELECTED"
    return "NO-PATH-TO-ASSERTED-TARGET"


def main() -> int:
    unknown = [(n, p) for n, v in NODES.items() for p in v[2] if p not in NODES]
    if unknown or has_cycle():
        print("FAIL unknown parents or cycle", unknown)
        return 1
    print(f"nodes {len(NODES)}, statements {len(ASSERTS)}, acyclic")
    for name in ASSERTS:
        ancestors = reach(name, False)
        flags = sorted(
            a
            for a in ancestors
            if NODES[a][0] in ("target", "repair", "choice", "hidden")
        )
        print(f"{name:13s} {classify(name):42s} <- {', '.join(flags) or '-'}")
    print("\nincompatible premise values:")
    for premise, values in PREMISES.items():
        print(f"- {premise}")
        for value, users in values.items():
            print(f"    {value}: {', '.join(users)}")
    free = [n for n in ASSERTS if not reach(n, False) & set(TARGETS)]
    print(
        "\nstatements with no target among their ancestors:", ", ".join(free) or "none"
    )
    print("\nsensitivity: every 'chosen' edge dropped")
    for name in ASSERTS:
        ancestors = reach(name, True)
        if not ancestors & set(TARGETS):
            flags = sorted(
                a for a in ancestors if NODES[a][0] in ("repair", "choice", "hidden")
            )
            held = sorted(a for a in ancestors if NODES[a][3] & set(TARGETS))
            note = f"  (premise contains a target: {', '.join(held)})" if held else ""
            print(f"  free {name:13s} <- {', '.join(flags) or '-'}{note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
