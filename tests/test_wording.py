"""2.11.0: every line stands in a box, and the page says what the code does."""

from __future__ import annotations

import ast
import re
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from convergence.verdict import PILLARS, explain_read, p_text, read_text
from core.config import EDGE_ALPHA
from ui.copy import DATA_NAMES, GLOSSARY, data_cols
from ui.tabs.page_data import build_record

ROOT = Path(__file__).resolve().parents[1]
FILES = [ROOT / "app.py", ROOT / "ui/components.py", ROOT / "ui/copy.py", ROOT / "convergence/verdict.py",
         ROOT / "convergence/system_views.py", ROOT / "pipeline/shell.py", *sorted((ROOT / "ui/tabs").glob("*.py"))]


def said(path: Path) -> list[str]:
    """Every string in the code that is not a docstring, an f-string's fixed parts included."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    docs = {id(n.body[0].value) for n in ast.walk(tree)
            if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef)) and n.body
            and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant)}
    return [n.value for n in ast.walk(tree)
            if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in docs]


BANNED = re.compile(r"\+\d+D\b|\bHAC\b|non-overlapping|trading days?\b|\bTheiler|\bpurge gap|Conclusion C|"
                    r"\b(on|reads?|date) today\b|period\(s\)|\bstarved\b|Today's Read")


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.stem)
def test_no_code_or_short_form_reaches_the_page(path):
    found = [s for s in said(path) if BANNED.search(s)]
    assert not found, found


def test_the_scan_can_fail(tmp_path):
    bad = tmp_path / "x.py"
    bad.write_text('"""+10D in a docstring is not shown."""\nx = 3\ny = f"after +10D is {x}"\n', encoding="utf-8")
    assert [s for s in said(bad) if BANNED.search(s)] == ["after +10D is "]


def test_no_note_is_drawn_on_the_bare_page():
    calls = [p.name for p in FILES if "tabs" in str(p) and "render_note(" in p.read_text(encoding="utf-8")]
    assert not calls, calls


def _nko(top, bot, agr, z, v, two=True):
    comps = [{"id": f"{p}{i}", "pillar": p, "label": f"{p} input {i}", "z": x} for p, xs in z.items()
             for i, x in enumerate(xs)]
    return {"value": v, "two_system": two, "pillars": {"top_down": top, "bottom_up": bot, "agreement": agr},
            "components": comps}


def test_the_sentence_under_the_read_is_so_for_any_pillars():
    """It once named a driver that leaned the other way, and called pillars on one side cancelling out."""
    rng = np.random.default_rng(11)
    drivers = 0
    for _ in range(4000):
        z = {p: rng.normal(0, 1.3, 3) for p in PILLARS}
        t, b, a = (float(x.mean()) for x in z.values())
        v = float(np.clip((t + b + a) * 30 + rng.normal(0, 25), -100, 100))
        text = explain_read(_nko(t, b, a, z, v))
        assert "nan" not in text and "None" not in text and "cancel" not in text
        m = re.match(r"Driven by .*?\((top-down|bottom-up|agreement) ([+−])(\d+\.\d)\)", text)
        if m:
            drivers += 1
            assert (m[2] == "+") == (v > 0), text
            assert abs({"top-down": t, "bottom-up": b, "agreement": a}[m[1]]) >= 0.25, text
            led = re.search(r"led by [^(]*\(([+−])", text)
            assert led is None or (led[1] == "+") == (v > 0), text
    assert drivers > 1000


def test_a_figure_never_rounds_across_its_line():
    for p in (0.0499996, 0.0496, EDGE_ALPHA - 1e-6):
        assert p_text(p) == "below 0.001" or float(p_text(p)) <= EDGE_ALPHA
    assert p_text(0.0) == "below 0.001" and p_text(0.58) == "0.58" and p_text(None) == "—"
    assert read_text(-42.7) == "−43" and read_text(29.8) == "+29.8" and read_text(10.2) == "+10.2"


def test_the_record_prints_what_its_headings_say():
    idx = pd.bdate_range("2026-01-01", periods=3)
    raw = pd.DataFrame({"Forecast": [0.01, -0.02, np.nan], "Label": [0.0, 0.05, np.nan],
                        "ModelSpread": [0.0066] * 3, "Valid": [True, True, False]}, index=idx)
    r = build_record({"aarambh_ts": raw, "run_config": {"forward_mode": True},
                      "conclusion_frame": pd.DataFrame({"NKO": [1.0, 2.0, 3.0], "state": ["CONFIRM", "NO_DATA", "CONTRADICT"],
                                                        "agreement_ratio": [0.5, 0.6, 0.7]}, index=idx)})
    assert r["Forecast change %"].iloc[0] == pytest.approx(1.005, abs=1e-3)
    assert r["Actual change %"].iloc[1] == pytest.approx(5.127, abs=1e-3)
    assert r["Model spread"].iloc[0] == pytest.approx(0.66) and r["Agreement %"].iloc[0] == 50.0
    assert list(r["Nirnay with Aarambh"]) == ["agrees", "no stock data", "disagrees"]
    assert not {"NKO", "zA", "zN", "C", "Kappa"} & set(r.columns)


def test_every_column_of_the_record_has_a_name():
    for forward in (True, False):
        assert all(c in DATA_NAMES for c in data_cols(forward) if c != "Date")
    assert len(set(DATA_NAMES.values())) == len(DATA_NAMES)
    assert len({k for k, _ in GLOSSARY}) == len(GLOSSARY)
