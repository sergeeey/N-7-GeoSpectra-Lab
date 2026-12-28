"""The exports of docs/gates_tracker.md must not lose content that carries a correction."""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TRACKER = ROOT / "docs" / "gates_tracker.md"

spec = importlib.util.spec_from_file_location("export_results", ROOT / "scripts" / "export_results.py")
export_results = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export_results)


@pytest.fixture(scope="module")
def rows():
    return export_results._parse_table(TRACKER.read_text(encoding="utf-8"))


def test_committed_json_matches_tracker(rows, tmp_path):
    out = tmp_path / "gates_tracker.json"
    export_results.export_json(rows, out, TRACKER)
    fresh = json.loads(out.read_text(encoding="utf-8"))
    committed = json.loads((ROOT / "docs/exports/gates_tracker.json").read_text(encoding="utf-8"))
    fresh.pop("generated")
    committed.pop("generated")
    assert committed == fresh


def test_dependencies_refer_to_existing_gates(rows):
    gates = {r["Gate"] for r in rows}
    for gate, needs in export_results.DEPENDS_ON.items():
        assert {gate, *needs.split(", ")} <= gates


def test_row_with_wrong_cell_count_is_rejected():
    text = "<!-- Parser anchor -->\n| A | B |\n|---|---|\n| 1 | 2 | 3 |\n"
    with pytest.raises(ValueError, match="Expected 2 cells"):
        export_results._parse_table(text)


def test_missing_correction_notice_is_rejected():
    with pytest.raises(ValueError, match="correction notice"):
        export_results._correction_notice("# Title\n")


def _pdf_text(fitz, source):
    with fitz.open(stream=source, filetype="pdf") as doc:
        return " ".join(" ".join(page.get_text() for page in doc).split())


def test_pdf_prints_greek_numbers_and_notice(rows, tmp_path):
    pytest.importorskip("reportlab")
    pytest.importorskip("matplotlib")
    fitz = pytest.importorskip("fitz")
    out = tmp_path / "gates_tracker.pdf"
    export_results.export_pdf(rows, out, TRACKER)
    text = _pdf_text(fitz, out.read_bytes())
    assert "λ=FREE_COUPLING_PARAMETER" in text
    assert "S³×S⁶" in text
    assert "N_gen = 3 is not established" in text
    assert "Key Result" in text
    committed = (ROOT / "docs/exports/gates_tracker.pdf").read_bytes()
    assert _pdf_text(fitz, committed) == text

    def squeeze(cell):
        # reportlab draws 𝕆 (U+1D546) correctly but truncates its code in the text layer to U+1D54
        return "".join(cell.replace("**", "").replace("`", "").replace("𝕆", "\u1d54").split())

    printed = squeeze(text)
    assert squeeze(export_results._correction_notice(TRACKER.read_text(encoding="utf-8"))) in printed
    missing = [(row["Gate"], column) for row in rows for column, cell in row.items() if squeeze(cell) not in printed]
    assert missing == []
