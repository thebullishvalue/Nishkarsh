"""
Nishkarsh — Overview: the read, then why (Tattva's Overview grammar).

ANSWER → ANCHOR → SIGNAL → TRUST → STATE → DETAIL, compressed onto one screen: six numbers
across the top answer "what does it read and how far can I trust it" (no tooltips, as on
Tattva's Overview — the section description and the card below carry the explanation); the
Inference Chain
under them answers "why", for the reader who wants it. Both are built from ONE object, the
read verdict (``conclusion["verdict"]``, built once per run by
``convergence.verdict.build_read_verdict``), so the strip, the card and every page's command
bar cannot disagree. This page formats only.
"""

from __future__ import annotations

import streamlit as st

from convergence.views import NET_NO_LEAN, PILLAR_NO_LEAN
from core.config import CONV2_TIER_WEAK
from ui.components import (
    _d, _str, fmt, num, pretty_date, render_empty_state, render_hero_card, render_kpi_strip, render_section_header, signed,
    tone_of,
)

def _title(word: str) -> str:
    """'STRONGLY BULLISH' → 'Strongly Bullish' (the card value; CSS does not case values)."""
    return " ".join(w[:1].upper() + w[1:].lower() for w in _str(word, "—").split())


def kpi_items(v: dict) -> list[dict]:
    """The Overview KPI strip from the verdict — six cards, numbers formatted, nothing computed."""
    k = _d(v.get("kpi"))
    side = _str(v.get("side"))
    tier = _str(k.get("tier") or v.get("tier"))
    vt = _str(k.get("value_text") or v.get("value_text"), "—")
    if tier in ("STRONG", "MODERATE", "WEAK"):
        read_sub = f"{tier.lower()} · {vt}"
    elif tier == "NO LEAN":
        read_sub = f"inside ±{CONV2_TIER_WEAK:g} · {vt}"
    else:
        read_sub = "no reading for the latest date"
    pct = num(k.get("strength_percentile"))
    e = _d(k.get("edge"))
    ic, se = num(e.get("ic")), num(e.get("se"))
    chip = _title(_str(e.get("chip"), "No read"))
    b = _d(k.get("breadth"))
    net = num(b.get("net_pts"))
    bull, bear = num(b.get("bull_pct")), num(b.get("bear_pct"))
    breadth_sub = (f"{bull:.0f}% {_str(b.get('bull_label'))} · {bear:.0f}% {_str(b.get('bear_label'))}"
                   if bull is not None and bear is not None else "no Nirnay breadth for this run")
    b_day, read_day = _str(b.get("as_of")), _str(v.get("as_of"))
    if net is not None and b_day and pretty_date(b_day) != read_day:     # the stocks lag the read
        breadth_sub = f"as of {pretty_date(b_day)}, not the read's date"
    td = num(k.get("top_down_z"))
    ar = num(k.get("agreement_ratio"))
    return [
        {"label": "Read", "value": _title(v.get("signal") or "NO READ"), "subtext": read_sub,
         "color_class": "success" if side == "bull" else "danger" if side == "bear" else "neutral"},
        {"label": "Nishkarsh Oscillator", "value": vt,
         "subtext": (f"stronger than {pct:.0f}% of past readings" if pct is not None
                     else "no history to compare yet"),
         "color_class": "accent"},
        {"label": "Walk-Forward Edge", "value": signed(ic, "+.3f"),
         "subtext": f"{chip} · ± {se:.3f}" if se is not None else chip,
         "color_class": "info"},
        {"label": "Nirnay Net Breadth", "value": f"{signed(net, '+.0f')} pts" if net is not None else "—",
         "subtext": breadth_sub, "color_class": tone_of(net, NET_NO_LEAN)},
        {"label": "Top-Down Pillar", "value": f"{signed(td, '+.2f')}σ" if td is not None else "—",
         "subtext": "Aarambh, against its own past", "color_class": tone_of(td, PILLAR_NO_LEAN)},
        {"label": "Engine Agreement", "value": fmt(ar, ".0%") if ar is not None else "—",
         "subtext": ("Aarambh with Nirnay, on four counts" if ar is not None else "no stock data on the read's date"),
         "color_class": "neutral"},
    ]


def read_verdict() -> dict:
    """The run's verdict (built in the convergence layer). An older cached bundle without one is
    re-worded from its own payload by the same pure builder — never re-estimated."""
    ss = st.session_state
    con = _d(ss.get("conclusion"))
    v = _d(con.get("verdict"))
    if v:
        return v
    from convergence.verdict import build_read_verdict
    return build_read_verdict(con, _d(ss.get("precedent")).get("hero"))


def render_overview_page() -> None:
    v = read_verdict()
    if not _d(st.session_state.get("conclusion")):
        render_empty_state("No read for this run", "The run finished without a reading.", eyebrow="Overview")
        return
    render_kpi_strip(kpi_items(v), max_cols=6)
    render_section_header(
        "Inference Chain",
        "One reading from three pillars, each measured against its own past: Aarambh's top-down forecast, Nirnay's "
        "bottom-up breadth and their agreement. The read is their average, against its own past again; its "
        "walk-forward edge says how far to trust it, and the weakest link is named.",
        icon="target", accent="accent",
    )
    render_hero_card(v)
