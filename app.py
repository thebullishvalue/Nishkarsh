"""
Nishkarsh — Main Streamlit entrypoint.
निष्कर्ष (Nishkarsha) — "Conclusion / Inference"

NISHKARSH — one read of the Nifty 50, graded. Aarambh forecasts it from the top down,
Nirnay reads its fifty stocks from the bottom up, and the Nishkarsh Oscillator reads them as
one — graded by its own walk-forward record, with the weakest link named.

The whole analysis lives in the headless ``pipeline`` package; this file only collects the
data source, calls ``pipeline.run.run_pipeline`` and renders the C-PIPE session keys through
Tattva 2.8.0's shell ("Graphite"): appearance first → one progress slot → the rail →
cold start or the run → the page shell (tape → command bar → notice rail) →
``st.navigation`` pages → footer. Pages are thin wrappers over the one run; none recompute.

Usage:
    streamlit run app.py
"""

from __future__ import annotations

import os

# ── BLAS thread pinning + numba cache: MUST precede the numpy / numba imports ──
# One BLAS thread is fastest for the walk-forward's many small solves (the pipeline also
# wraps every run in threadpool_limits(1)); the numba cache lives outside the watched tree
# so Streamlit's file watcher never reruns the script mid-compile.
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
os.environ.setdefault("NUMBA_CACHE_DIR", os.path.join(os.path.expanduser("~"), ".cache", "nishkarsh", "numba"))

import html  # noqa: E402
import time  # noqa: E402
import logging  # noqa: E402
import sys  # noqa: E402
import warnings  # noqa: E402
from datetime import datetime, timedelta, timezone  # noqa: E402
from pathlib import Path  # noqa: E402

import pandas as pd  # noqa: E402
import streamlit as st  # noqa: E402

# Narrow, source-specific filters only (no blanket FutureWarning filter — A5-20).
warnings.filterwarnings("ignore", message=".*YF.download.*")
warnings.filterwarnings("ignore", category=UserWarning, module="yfinance")

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) in sys.path:
    sys.path.remove(str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT))

import boot

for attempt in boot.attempts():
    with attempt:
        from core.config import (  # noqa: E402
            COMPANY, DEFAULT_PREDICTORS, HISTORY_YEARS, PRODUCT_NAME, TIMEFRAME_TRADING_DAYS, VERSION,
        )
        from pipeline.config import PipelineConfig  # noqa: E402
        from pipeline.inputs import InputError, sheet_content_hash  # noqa: E402
        from pipeline.run import SESSION_KEYS, run_pipeline  # noqa: E402
        from pipeline.shell import redact, refresh_freshness  # noqa: E402
        from ui.components import (  # noqa: E402
            _d, _list, _str, asof_date, num, render_control_hint, render_header, render_kpi_strip, render_nav_brand,
            render_outcome_grid, render_system_grid,
            render_notice_rail, render_section_header, render_ticker, render_top_bar,
            render_warning_box,
        )
        from ui.tabs.page_aarambh import render_aarambh_page  # noqa: E402
        from ui.tabs.page_convergence import render_convergence_page  # noqa: E402
        from ui.tabs.page_data import render_data_page  # noqa: E402
        from ui.tabs.page_nirnay import render_nirnay_page  # noqa: E402
        from ui.tabs.page_overview import read_verdict, render_overview_page  # noqa: E402
        from ui.tabs.page_precedent import render_precedent_page  # noqa: E402
        from ui.tabs.page_system import render_system_page  # noqa: E402
        from ui import usage
        from ui.theme import inject_css, one_stays, keep_view, kept_appearance, progress_bar  # noqa: E402

SOURCES = ("Google Sheets", "Upload")
INSTRUMENT = "NIFTY 50"
_RESULTS_CACHE_MAX = 3
# Every key derived from a loaded sheet / run. Start over clears ALL of them (A5-02).
_DERIVED_KEYS = SESSION_KEYS + ("data", "run_analysis", "results_cache", "_result_key", "_sheet_info",
                                "_sources_kind", "_sources_override", "_force_next", "_today",
                                "precedent_summary", "_prec_key", "tf_selected", "_resolved")

#: The pages: the read (Overview); the engines led by Convergence — where the two systems meet and
#: the read itself is drawn — then its top-down source (Aarambh), its bottom-up source (Nirnay)
#: and the base rate (Precedent); then the system's own grading and the record. (section, title, icon,
#: url_path, render function, windowed). Windowed pages carry the chart window in their
#: primary panel and show "Window" in the command bar.
PAGES = (
    ("", "Overview", ":material/dashboard:", "overview", render_overview_page, False),
    ("Engines", "Convergence", ":material/merge_type:", "convergence", render_convergence_page, True),
    ("Engines", "Aarambh", ":material/monitoring:", "aarambh", render_aarambh_page, True),
    ("Engines", "Nirnay", ":material/hub:", "nirnay", render_nirnay_page, True),
    ("Engines", "Precedent", ":material/history:", "precedent", render_precedent_page, False),
    ("System", "System", ":material/monitor_heart:", "system", render_system_page, False),
    ("System", "Data", ":material/table_chart:", "data", render_data_page, True),
)

#: The page favicon — Tattva's mark pattern (a ring and a rising line), in the Paper cobalt.
_FAVICON = (  # Tattva's exact tab icon (its cobalt ring-and-line mark), in Tattva's own
              # base64 encoding — the same bytes, so the three apps' tabs match.
    "data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My"
    "5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PGNpcmNsZSBjeD0iMTIiIGN5PSIxMiIgcj0iMTAiIG"
    "ZpbGw9Im5vbmUiIHN0cm9rZT0iIzNENkZFOCIgc3Ryb2tlLXdpZHRoPSIyIi8+PHBhdGggZD0iTTggMTRsMy01ID"
    "IgMyAzLTQiIGZpbGw9Im5vbmUiIHN0cm9rZT0iIzNENkZFOCIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZW"
    "NhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiLz48L3N2Zz4="
)


#: A source's provenance (data.sources) in the log's words.
_SERVED = {"live": "live", "cache": "cached", "stale": "stale", "fallback": "archive", "empty": "failed"}


def _clear_derived(keep_data: bool = False) -> None:
    for k in _DERIVED_KEYS:
        if keep_data and k in ("data", "run_analysis", "_sheet_info", "_sources_kind", "_sources_override", "_today"):
            continue
        st.session_state.pop(k, None)


def _secret_sheet_url() -> str:
    """Configured sheet URL (secrets / env). NEVER rendered into the page (A5-12)."""
    try:
        url = st.secrets.get("aarambh", {}).get("google_sheets_url", "")
        if url:
            return str(url)
    except Exception:  # noqa: BLE001 — no secrets file
        pass
    return os.environ.get("AARAMBH_GOOGLE_SHEETS_URL", "")


def _load_sheet(url: str, force: bool):
    from data.fetcher import fetch_sheet
    return fetch_sheet(url, force=force)


# ─── Appearance ──────────────────────────────────────────────────────────────
#: The DURABLE record of the appearance choice — a plain session key, never a widget key.
#: Streamlit garbage-collects the state of any widget not instantiated during a run; the
#: appearance control sits at the foot of the rail, so every run that reruns before reaching
#: it (Run Analysis, Start over, Refresh) would drop it and flip the theme back. A plain key
#: is never collected.
_THEME_CHOICE = "theme_choice"

#: The two appearances. Paper (light, for reading and print) LEADS, and the order is the
#: default: ``theme_choice()`` falls back to APPEARANCES[0] for any unset or unrecognised
#: value, so first-in-tuple IS first-run — one fact, so the toggle and the default agree.
APPEARANCES = ("Paper", "Slate")


def theme_choice() -> str:
    """The appearance the user last chose, always one of ``APPEARANCES``."""
    choice = st.session_state.get(_THEME_CHOICE)
    return choice if choice in APPEARANCES else kept_appearance(APPEARANCES)


def _choose_appearance() -> None:
    """Runs before the page does, so the press draws it once. Stored after the control was read, it was drawn twice."""
    st.session_state[_THEME_CHOICE] = st.session_state["theme_mode"]


def _render_appearance_control() -> None:
    """The theme switch — LAST control in the rail, pinned to its foot by CSS
    (``.st-key-appearance``). Rendered exactly once per run (cold or loaded branch)."""
    with st.container(key="appearance"):
        st.markdown('<div class="sidebar-title">Appearance</div>', unsafe_allow_html=True)
        mode = st.segmented_control(
            "Appearance", list(APPEARANCES), key="theme_mode",
            on_change=one_stays("theme_mode", theme_choice(), _choose_appearance), label_visibility="collapsed",
            help="Slate — dark, for working. Paper — light, for reading and print.",
        )
        # Mirror the widget into the DURABLE key and rerun, so the stylesheet at the top of
        # main() is re-injected with the new value (no half-themed run).
        if mode is not None and mode != theme_choice():
            st.session_state[_THEME_CHOICE] = mode
            st.rerun()


# ─── Cold start ──────────────────────────────────────────────────────────────
def _render_header() -> None:
    """Cold-start masthead only; once a run is loaded the command bar carries identity."""
    render_header(PRODUCT_NAME, "Top-Down Forecast · Bottom-Up Breadth · One Inference")


#: The landing page's three segments, as data: Engines, Inputs & Scope, Run Outputs, in the
#: order Arthagati reads them. Plain words first; a method's name only where it helps.
_ENGINES = (
    ("Aarambh", "The forecast · top down",
     "Forecasts where the Nifty's valuation is heading over the next ten sessions, from the "
     "series in your sheet: valuation, interest rates and breadth. Each forecast is made only "
     "from data available at the time, so none has ever seen its own outcome, and the app "
     "shows how stretched the forecast is.",
     (("Looks ahead", "10 sessions"),
      ("Learns from", "Your sheet's market series"),
      ("Built as", "Four models, averaged"))),
    ("Nirnay", "The breadth · bottom up",
     "Reads each of the fifty Nifty stocks on its own — how stretched it is, and what kind of "
     "market it is in — then counts how many stand on each side. A move the stocks themselves "
     "are joining reads differently from one carried by a few of them.",
     (("Covers", "All 50 Nifty stocks"),
      ("Per stock", "Stretch and market regime"),
      ("Reads", "Share of stocks on each side"))),
    ("Nishkarsh", "The conclusion · one read",
     "Combines the forecast, the breadth and how far the two agree into one reading from −100 "
     "to +100. It is usually stronger when the two lean the same way than when they do not. "
     "Nothing in it is fitted to past returns, and every run re-tests whether it has "
     "anticipated the Nifty.",
     (("Combines", "Forecast · breadth · agreement"),
      ("Scale", "−100 bearish to +100 bullish"),
      ("Tested", "On every run"))),
)

_OUTPUTS = (
    ("One reading", "From strongly bearish to strongly bullish, with what is driving it and the "
                    "one thing that most limits how far it can be trusted."),
    ("Its track record", "The reading and each of its parts scored against what the Nifty "
                         "actually did, window by window: an honest answer to whether it has "
                         "worked."),
    ("A historical base rate", "What the Nifty did after the most similar past readings, "
                               "matched on the reading itself rather than on a model fitted to "
                               "returns."),
    ("The full record", "Every series behind the reading, joined by date, ready to explore or "
                        "export."),
)


def _render_landing_page() -> None:
    """Cold start: the claim, then Engines, Inputs & Scope and Run Outputs (Arthagati's three)."""
    st.markdown(
        '<div class="lede">'
        '<div class="lede-claim">Aarambh forecasts the Nifty’s valuation from the top down, Nirnay reads its fifty '
        'stocks from the bottom up, and Nishkarsh reads the two as one, graded by its own record, '
        'with the weakest link named.</div>'
        '<div class="lede-cta">Pick a data source in the rail, then <strong>Run Analysis</strong>.</div>'
        '</div>',
        unsafe_allow_html=True,
    )
    render_section_header(
        "Engines",
        "Two separate views of the Nifty and the one reading built from them: a forecast from "
        "the top, a count from the bottom, and where the two meet.",
        icon="cpu",
    )
    render_system_grid(_ENGINES)
    render_section_header(
        "Inputs & Scope",
        "What a run reads, and how far back it reaches.",
        icon="database",
    )
    render_kpi_strip(
        [
            {"label": "Nifty Stocks", "value": "50",
             "subtext": "Every current member, each read on its own; the present list is used for the "
                        "past too, which flatters that history slightly"},
            {"label": "Readings Combined", "value": "10 → 3",
             "subtext": "Four top-down, five bottom-up and one on agreement, grouped into three, "
                        "each compared only with its own past"},
            {"label": "Daily History", "value": f"{int(HISTORY_YEARS)} years",
             "subtext": "Of prices for each stock. Every value uses only what was known on its own date, so a later run adds "
                        "to the record without rewriting it"},
        ],
        max_cols=3, key="landing-coverage",
    )
    render_section_header(
        "Run Outputs",
        "Four things land on screen when a run finishes, each with the evidence behind it.",
        icon="target",
    )
    render_outcome_grid(_OUTPUTS)


def _render_footer() -> None:
    ist_now = datetime.now(timezone.utc) + timedelta(hours=5, minutes=30)
    st.markdown(
        f'<div class="app-footer"><div class="content">'
        f'© {ist_now.year} <strong>{html.escape(PRODUCT_NAME)}</strong>&nbsp;&nbsp;·&nbsp; '
        f'{html.escape(COMPANY)}&nbsp;&nbsp;·&nbsp; v{html.escape(VERSION)}&nbsp;&nbsp;·&nbsp; '
        f'{ist_now.strftime("%Y-%m-%d %H:%M:%S IST")}'
        f'</div></div>',
        unsafe_allow_html=True,
    )


# ─── Rail: Model readout ─────────────────────────────────────────────────────
def _resolve_inputs(df: pd.DataFrame) -> dict | str:
    """Target, date column and predictors — the defaults the retired "Model settings" controls
    defaulted to (rule 28: the model is not user-configurable). Returns an error string when the
    sheet cannot carry a run."""
    from data.numbers import to_number
    filled = {c: df[c].notna() for c in df.columns}        # blank rows below the data do not count
    numeric = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])
               or (filled[c].any() and to_number(df[c][filled[c]]).notna().mean() > 0.9)]
    date_cols = [c for c in df.columns if "date" in str(c).lower()] or [c for c in df.columns if c not in numeric]
    if len(numeric) < 2 or not date_cols:
        return "The sheet needs a date column and at least 2 numeric columns."
    date_col = date_cols[0]
    choices = [c for c in numeric if c not in date_cols]
    if not choices:
        return "The sheet needs at least 2 numeric columns besides the date."
    target = "NIFTY50_PE" if "NIFTY50_PE" in choices else choices[0]
    available = [c for c in choices if c != target]
    features = tuple(p for p in DEFAULT_PREDICTORS if p in available) or tuple(available[:3])
    return {"target": target, "date_col": date_col, "features": features}


def _sheet_problem(note) -> str:
    """Why the sheet could not be fetched, in words; the note the fetch left is in the log."""
    t = str(note or "").lower()
    if "not a google sheets url" in t or "invalid google sheets url" in t:
        return "That is not the link of a Google Sheet"
    if "sheet is empty" in t or "no rows" in t:
        return "The sheet has no rows"
    if "timed out" in t:
        return "Google Sheets did not answer in time"
    if "circuit" in t:
        return "Google Sheets has just failed several times, so the app waits half a minute before it asks again"
    if "http 4" in t or "html page" in t or "content-type" in t:
        return "Google did not give the sheet: check the link, and that anyone with the link can view it"
    return "The sheet could not be fetched from Google Sheets"


def _run_failed(title: str, why: str, then: str = "Use Start over to load another sheet.", log: str = "") -> None:
    """A run that could not be made, on a page that still has its header and footer: it stood alone on an empty one."""
    usage.event("run", "failed", once=True, why=log or why)
    _render_header()
    render_warning_box(title, f"{why.rstrip('. ')}. {then}")
    _render_footer()


# ─── Main ────────────────────────────────────────────────────────────────────
def main() -> None:
    st.set_page_config(page_title="NISHKARSH | Nifty 50 Inference", page_icon=_FAVICON, layout="wide",
                       initial_sidebar_state="expanded")
    # Resolve the appearance BEFORE anything is styled, from the DURABLE key — so CSS, charts,
    # tables and iframes agree on one value for the whole run.
    st.session_state["theme"] = "light" if theme_choice() == "Paper" else "dark"
    inject_css(theme=st.session_state["theme"])
    keep_view("nishkarsh_window", "tf_selected", (*TIMEFRAME_TRADING_DAYS, "ALL"), "6M")
    # The terminal's masthead, once per process; library and module logs join the run trace.
    from core.logger_config import console as _console, capture_library_output, route_logging
    capture_library_output()
    route_logging(_console, names=("data", "engines", "convergence", "pipeline"))
    _console.banner(PRODUCT_NAME, VERSION, "Top-Down Forecast · Bottom-Up Breadth · One Inference")
    usage.begin()
    usage.view(window=st.session_state.get("tf_selected"), theme=theme_choice())
    # Read by default_chart_context: every panel's context line reads "NIFTY 50 · 6M · units".
    st.session_state["active_target"] = INSTRUMENT
    # ONE main-area progress slot, used from the first click (no sidebar spinners).
    progress_container = st.empty()
    ss = st.session_state

    # ─── The control rail: Instrument → Model → Session → Appearance ──────
    # st.navigation (called once a run exists) pins its page nav to the TOP of the sidebar;
    # the brand is emitted here and lifted above it by CSS (`.nav-brand`).
    with st.sidebar:
        render_nav_brand()
        st.markdown('<div class="sidebar-title">Instrument</div>', unsafe_allow_html=True)
        # A select, as every choice in the family's rails is; the configured sheet comes first.
        source = st.selectbox("Data source", SOURCES, index=0, key="data_source",
                              help="Where the sheet of valuation, interest-rate and breadth series comes from. Stock and "
                                   "index prices are fetched by the app. Another choice clears the run that is open.")
        if ss.get("_sources_kind") and ss["_sources_kind"] != source:
            _clear_derived()                       # switching source discards everything derived
        has_data = "data" in ss and bool(ss.get("run_analysis"))
        problem = None      # why the data could not be read: said on the start screen, which keeps its Run button

        if source == "Upload":
            up = st.file_uploader("Sheet file", type=["csv", "xlsx"], help="One row per date, a date column, and the "
                                  "valuation, interest-rate and breadth series as the other columns.")
            if up is not None and not has_data and st.button("Run Analysis", type="primary", width="stretch"):
                since = time.perf_counter()
                progress_bar(progress_container, 2, "Reading Uploaded Sheet", up.name)
                try:
                    df = pd.read_csv(up) if up.name.lower().endswith(".csv") else pd.read_excel(up)
                    wrong = _resolve_inputs(df)
                    problem = wrong if isinstance(wrong, str) else None
                except Exception as e:  # noqa: BLE001 — said on the page; its own words go to the log
                    logging.getLogger("pipeline").warning("upload not read: %s: %s", type(e).__name__, redact(e))
                    problem = "The file could not be opened as a table: it must be a CSV or an Excel file with one row per date"
                usage.event("source", "failed" if problem else "ok", "uploaded sheet", since=since, why=problem,
                            rows=None if problem else len(df))
                if problem:             # it was kept as the session's data, and only Start over brought Run back
                    progress_container.empty()
                else:
                    from data.sources import FetchResult
                    ss.update(data=df, run_analysis=True, _sources_kind=source,
                              _sheet_info=FetchResult(None, "live", None, [], f"upload {up.name}"))
                    st.rerun()
            elif up is None and not has_data:
                render_control_hint("CSV or Excel · one row per date")
        elif source == "Google Sheets":
            secret = _secret_sheet_url()
            if secret:
                render_control_hint("The sheet set up for this app")
                url = secret
            else:
                url = st.text_input("Sheet URL", value="", placeholder="Paste a Google Sheets link",
                                    help="The link of a sheet that anyone with the link can view, opened on the tab "
                                         "that holds the series.")
                render_control_hint("Shared so that anyone with the link can view")
            refreshing = has_data and ss.get("_force_next") and ss.get("_sources_kind") == source
            if (not has_data and st.button("Run Analysis", type="primary", width="stretch")) or refreshing:
                r = None
                if url:
                    progress_bar(progress_container, 2, "Fetching Sheet", "Google Sheets · CSV export")
                    since = time.perf_counter()
                    r = _load_sheet(url, force=bool(ss.get("_force_next")))
                    usage.event("source", _SERVED.get(r.provenance, "live") if r.value is not None else "failed", "sheet",
                                since=since, rows=None if r.value is None else len(r.value),
                                by="refresh" if refreshing else "run",
                                why=redact(r.note or "no data") if r.value is None else None)
                if r is None:
                    problem = "No link was given: paste the link of your Google Sheet"
                elif r.value is None:
                    if refreshing:      # keep the last-good sheet; say so on the next render
                        ss["_pending_notices"] = [{"kind": "warning", "title": "Not refreshed",
                                                   "body": f"{_sheet_problem(r.note)}. The figures shown are from "
                                                           "the last time it was read."}]
                    else:
                        progress_container.empty()
                        problem = _sheet_problem(r.note)
                else:
                    from data.sources import FetchResult
                    ss.update(data=r.value, run_analysis=True, _sources_kind=source,
                              _sheet_info=FetchResult(None, r.provenance, r.as_of, list(r.missing), r.note))
                if not has_data and not problem:
                    st.rerun()

    df = ss.get("data") if ss.get("run_analysis") else None

    # ─── Cold start ───────────────────────────────────────────────────────
    if df is None:
        with st.sidebar:
            _render_appearance_control()
        # A session that HAD a run and lost its data is not a cold start — say so, and clear the
        # stale flags so the rail stops advertising a live session.
        expired = bool(ss.get("run_analysis") and "data" not in ss)
        if expired:
            for k in ("run_analysis", "results_cache", "_result_key"):
                ss.pop(k, None)

        def _cold_start() -> None:
            _render_header()
            if expired:
                render_warning_box(
                    "Session data expired",
                    "This session had a finished run, but the server no longer holds its data. Run the analysis "
                    "again to rebuild it.")
            if problem:
                render_warning_box("Sheet not read", f"{problem.rstrip('. ')}. Check the source in the "
                                   "rail, then Run Analysis again.")
            _render_landing_page()

        _hidden_pages(_cold_start, failed=problem or "")
        return

    # ─── Rail, loaded: Session · Appearance ─────────────────────────────────
    with st.sidebar:
        st.markdown('<div class="sidebar-title">Session</div>', unsafe_allow_html=True)
        do_refresh = st.button(
            "Refresh data", type="secondary", width="stretch",
            help="Fetch the sheet and the market data again now, not from saved copies, and run the analysis on them.")
        do_restart = st.button(
            "Start over", type="secondary", width="stretch",
            help="Clear this session's data and results, and go back to the start screen.")
        if do_restart:
            usage.event("session", "reset", by="Start over")
            _clear_derived()
            st.rerun()
        if do_refresh:
            _clear_derived(keep_data=True)
            ss["_force_next"] = True
            st.rerun()
        _render_appearance_control()

    resolved = _resolve_inputs(df)
    if isinstance(resolved, str):
        _run_failed("Sheet not usable", resolved)
        return
    try:
        cfg = PipelineConfig.build(today=ss.get("_today"), target=resolved["target"], features=resolved["features"],
                                   date_col=resolved["date_col"], kappa_enabled=True)
    except ValueError as e:
        _run_failed("Sheet not usable", str(e))
        return
    result_key = f"{cfg.fingerprint()}|{sheet_content_hash(df)}|{ss.get('_sources_kind')}"
    cache = ss.setdefault("results_cache", {})

    if ss.get("_result_key") != result_key:
        if result_key in cache:
            ss.update(cache.pop(result_key))
            cache[result_key] = {k: ss[k] for k in SESSION_KEYS}
            usage.event("run", "cached", held_by="this session")
            ss["_result_key"] = result_key
        else:
            # Market data: Yahoo first, NSE archives on failure. `_sources_override` is the offline
            # injection point for tests and headless use only — the rail offers no such source.
            sources = ss.get("_sources_override")
            if sources is None:
                from data.nse_archive import AutoSources
                sources = AutoSources()
            done, since = [0], time.perf_counter()

            def _progress(pct, title, sub=""):
                done[0] = max(done[0], int(pct))       # monotonic, whatever the caller reports
                progress_bar(progress_container, done[0], title, sub)   # progress_bar escapes

            try:
                result = run_pipeline(df, cfg, sources, progress=_progress, force=bool(ss.pop("_force_next", False)),
                                      sheet_info=ss.get("_sheet_info"), today=ss.get("_today"))
            except InputError as e:
                progress_container.empty()
                _run_failed("Sheet not usable", str(e))
                return
            except Exception as e:  # noqa: BLE001 — said on the page; the trace goes to the log
                logging.getLogger("pipeline").exception("run failed")
                progress_container.empty()
                _run_failed("Run not finished", "The analysis stopped on an error, which is in the app's log", "Use Refresh data "
                            "to try again, or Start over to load another sheet.", log=f"{type(e).__name__}: {redact(e)}")
                return
            progress_container.empty()
            bundle = result.to_session_state()
            ss.update(bundle)
            cache[result_key] = bundle
            while len(cache) > _RESULTS_CACHE_MAX:
                cache.pop(next(iter(cache)))
            ss["_result_key"] = result_key
            usage.event("run", "ok", since=since, rows=len(df))
            st.rerun()

    _render_pages()


# ─── The page shell ──────────────────────────────────────────────────────────
def _shell_context() -> dict:
    """Everything the shell prints, read once from the run (built in the pipeline)."""
    ss = st.session_state
    rr = _d(ss.get("run_report"))
    v = read_verdict()
    notices = [n for n in _list(rr.get("notices")) if isinstance(n, dict)]
    notices += [n for n in _list(ss.get("_pending_notices")) if isinstance(n, dict)]
    fresh, notices = refresh_freshness(_d(rr.get("freshness")), notices, ss.get("_today"))
    return {"tape": _list(rr.get("tape")), "quote": _d(rr.get("quote")), "fresh": fresh,
            "notices": notices, "verdict": v}


def _top_bar(ctx: dict, *, windowed: bool = False) -> None:
    """The page shell, identical on every page: the TAPE (the stocks) above the COMMAND BAR
    (the index and its read) above the NOTICE RAIL (the caveats on it). The bar names the chart
    window only on pages whose charts it frames."""
    v, q, f = ctx["verdict"], ctx["quote"], ctx["fresh"]
    render_ticker(ctx["tape"])
    read = _str(v.get("signal"), "NO READ")
    vt = _str(v.get("value_text"))
    meta = [("Read", f"{read} · {vt}" if vt and vt != "—" else read),
            ("Horizon", f"{int(num(v.get('horizon')) or 10)} sessions"),
            ("As of", asof_date(f.get("as_of") or q.get("as_of")))]
    if windowed:
        tf = st.session_state.get("tf_selected")
        meta.insert(1, ("Window", tf if tf in (*TIMEFRAME_TRADING_DAYS, "ALL") else "6M"))
    render_top_bar(target=INSTRUMENT, price=num(q.get("last")), change_pct=num(q.get("chg_pct")),
                   status_label=_str(f.get("label")), status_tone=_str(f.get("tone"), "neutral"),
                   meta_items=meta, band={"Read": ""})
    render_notice_rail(ctx["notices"])


def _safe_render(name: str, fn) -> None:
    """Render a page's content; a failure says which page and why, and the app stays up."""
    try:
        fn()
    except Exception as e:  # noqa: BLE001 — one page, not the app
        usage.broken(name, e)
        render_warning_box(f"{name} could not be drawn", "The page stopped on an error, which is in the app's log. The other pages "
                           "still work; if this one fails again, use Refresh data in the rail.")


def _page_fn(title: str, render, windowed: bool):
    def _page() -> None:
        with usage.drawing(title):
            _top_bar(_shell_context(), windowed=windowed)
            _safe_render(title, render)
    _page.__name__ = f"page_{title.lower()}"
    return _page


def _hidden_pages(render, failed: str = "") -> None:
    """Register every page, hidden, each drawing ``render`` (the landing page).

    Before a run there is nothing for the pages to show, and the app used to return before
    registering them at all. A session that starts on a page's address, or restarts under an
    open one (Streamlit Cloud reboots the app on every push to main, and wakes a sleeping one
    the same way), then held links to pages it had never registered: the landing page showed,
    and every link in the rail did nothing until the next run. Registered and hidden, every
    address resolves, the stale links go, and the page the reader was on comes back after Run.
    """
    def page() -> None:
        with usage.drawing("Start", failed=failed):
            render()
            _render_footer()

    st.navigation([st.Page(page, title=title, icon=icon, url_path=url, default=(i == 0))
                   for i, (_, title, icon, url, _render, _windowed) in enumerate(PAGES)],
                  position="hidden").run()


def _render_pages() -> None:
    if st.session_state.get("tf_selected") not in (*TIMEFRAME_TRADING_DAYS, "ALL"):
        st.session_state["tf_selected"] = "6M"
    sections: dict[str, list] = {}
    for section, title, icon, url, render, windowed in PAGES:
        sections.setdefault(section, []).append(
            st.Page(_page_fn(title, render, windowed), title=title, icon=icon, url_path=url,
                    default=(title == PAGES[0][1])))
    nav = st.navigation(sections, position="sidebar")
    nav.run()
    st.session_state.pop("_pending_notices", None)     # shown on this render
    _render_footer()


if __name__ == "__main__":
    main()
