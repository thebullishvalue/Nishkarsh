# Nishkarsh — Edge Ledger

_The single, authoritative statement of what Nishkarsh has and has not shown. Every edge
word the app or the run log prints (EDGE, TRADEABLE, confirms, adds value, durable) must be
traceable to a row here **and** to the run-time instrument that measures it on your data._

Status vocabulary:

| Status | Meaning |
|---|---|
| **PROVEN** | Passed its pre-registered test out-of-sample on real data, net of costs where relevant. |
| **PROVISIONAL** | A real lead under a valid test, but a required check is still open. |
| **CONTAMINATED** | The evidence was produced by code later found to leak; must be re-measured. |
| **UNTESTED** | No valid measurement exists yet. The instrument exists and reports on every run. |
| **FALSIFIED** | Tested properly and found absent (or inverted). Kept so it is not re-litigated. |

> **2.0.0 was built and verified on seeded synthetic worlds.** Real-data evidence so far: the
> owner's sheet (2026-11-08, L-03/L-04) and a full two-system run with all 50 constituents
> from NSE's official archives (2026-11-09, L-05/L-12).

> **2.3.0 — Nirnay polarity changed to "trend" (owner decision).** Rows L-05, L-12 and L-13 were measured under
> the contrarian polarity; under trend (same data) the lift inverts (−0.345, p 0.97), the agreement oscillator falls to
> IC +0.035 and the Nishkarsh Oscillator to −0.019 — all UNPROVEN. See `docs/research/NIRNAY_POLARITY_CHANGE.md`.

> **2.5.44 — the bhavcopy measurements used unadjusted splits.** Until 2.5.44 the NSE archive loader took the
> bhavcopy's previous close for an adjusted one, which it is not. Every bhavcopy-based number below (L-05, L-12, L-13, and the
> polarity table) was measured with split and bonus days read as crashes of 25–67% and with nine of the 50 histories cut
> at an ISIN change. The owner's sheet was not available to repeat them. On a **stand-in** sheet built from NSE's own
> index file (Nifty P/E target; P/B and dividend yield as predictors; not the owner's predictors), the same pipeline
> on old, corrected and Yahoo prices gives:
>
> | Trend polarity, h = 10 | Old | Corrected | Yahoo |
> |---|---|---|---|
> | The read, IC (83 windows) | −0.139, p 0.89 | **−0.143, p 0.90** | −0.132, p 0.88 |
> | Signed agreement, IC (108) | −0.078, p 0.78 | **−0.076, p 0.78** | −0.073, p 0.77 |
> | Convergence-Lift | +0.137, p 0.27 | **+0.104, p 0.32** | +0.122, p 0.29 |
>
> The correction moves these numbers by a small fraction of their sampling error and changes no status. The
> stand-in does not reproduce L-05's lead: under the contrarian polarity it was measured with, the lift here is −0.104
> (p 0.68). The recorded values stand as history and should be re-run on the owner's sheet.
> Evidence: `docs/evidence/2026-12-25_nse_adjustment_remeasured.json`.

## Ledger (status changes since 2.0.0 are noted above and in each row)

| ID | Claim | Status | Evidence so far | Run-time instrument |
|---|---|---|---|---|
| L-01 | Levels-mode PE fair value forecasts returns | **FALSIFIED** | `R² vs RW` −15.8; signal INVERTED at 252/756 (BUY preceded declines, p<0.05); the 15/30 "t≈4.8" was an overlapping-window artifact (non-overlapping t≈1.1). | Levels mode is labelled *valuation context* only. |
| L-02 | Macro panels improve Aarambh | **FALSIFIED** | R² −4 (raw) / −47 (combined PCA) / −0.78 and INVERTED (stationarized PCA). | `AARAMBH_PCA_PREDICTORS = False`. |
| L-03 | Predictive Aarambh forecast has directional IC vs the index | **NOT REPLICATED (real data, 2.0.1)** | The +0.14 of FINDINGS §6 was measured on a pre-purge engine. Re-measured on the owner's sheet with the purged 2.0 engine (label: the sheet's IST-dated NIFTY column; Aarambh-only, no constituent data in that run): default predictors, 2019–2026 OOS, IC **+0.037**, n 164, p 0.33, 95% bootstrap CI [−0.08, +0.16]; without INIRYY (history from 2008), 2014–2026 OOS, IC **−0.034**, n 298, p 0.71, CI **[−0.12, +0.05]** — the claimed +0.14 lies outside it. Yearly ICs flip sign (+0.43 2014 … −0.45 2026). Evidence: `docs/evidence/2026-11-08_real_sheet_*.json`. | `conclusion.edge` on every run; re-test with ^NSEI + Nirnay on a deploy with market data. |
| L-04 | The directional forecast survives transaction costs | **FALSIFIED on current evidence** | Net Sharpe at 5 bps −0.30 (2019–2026) and −0.46 (2014–2026); negative even at 0 bps. | `conclusion.backtest`. |
| L-05 | Nirnay adds information to Aarambh ("agreement is information") | **PROVISIONAL — lead not reproduced on the 2.5.44 stand-in** | 2026-11-09, real constituents (NSE bhavcopies): Aarambh IC +0.084 when Nirnay confirms vs −0.261 when it contradicts (52 / 74 windows), lift +0.345, one-sided p 0.033 — but phase-unstable (−0.20 … +0.35 across start offsets) and the walk-forward out-of-sample check has not improved on Aarambh alone. | `conclusion.lift` + `conclusion.oos` on every run. |
| L-06 | The v1 4-dimension calibrated convergence score has an edge | **FALSIFIED (as a calibration)** | The 8 calibrated parameters are not identified: IC moves 0.008 across 200 random weight vectors vs a sampling sd of 0.06; `w_direction` has zero effect; thresholds never touch the IC; the acceptance gate accepted 9–12% of pure-noise runs. | Retired in 2.0.0. The four dimensions survive only as descriptive *agreement anatomy*. |
| L-07 | The DDM-on-DDM conviction carries the 10-day edge | **FALSIFIED (as the headline)** | Stacked-filter centroid lag ≈ 20 trading days against a 10-day horizon; out-of-sample IC of the v1 hero series +0.045–0.065 vs Aarambh-only +0.10–0.14 in matched synthetic worlds. | Retired from the conclusion path; `conclusion.chain` reports IC at each stage. |
| L-08 | Divergence types (AARAMBH_LEADS / NIRNAY_LEADS / CONTRADICTION) are informative | **UNTESTED** | v1 detector could never emit CONTRADICTION and scored missing-data days as divergences. | `conclusion.events` (rebuilt, one state machine) — descriptive only. |
| L-09 | MMR (macro → constituent) carries signal | **FALSIFIED** | `MMR Quality` ≈ 0.012; MMR is 0.83-correlated with a plain price-vs-MA z-score. | Kept as a Nirnay sub-component; not an edge claim. |
| L-10 | Precedent (analog) base rate is a stronger directional read | **UNTESTED** | The "historically stronger" claim was imported from another project (Tattva) and never measured here; on a pure null the v1 precedent row leaned directionally 41% of the time. | Precedent shows `k/n up vs unconditional %` with a binomial p; it votes in the hero only when significant. |
| L-11 | Custom engineered predictors improve the forecast | **UNTESTED** | Inert for Aarambh in predictive mode (the PCA gate is bypassed there); feed MMR only. | — |
| L-12 | The Signed Agreement Oscillator (consensus × agreement ratio) is a directional buy/sell read | **UNPROVEN — positive lead** | Pre-registered test (docs/research/AGREEMENT_OSCILLATOR_*.md): IC +0.091, HAC t 1.92, CI [−0.008, +0.190], 5/7 years positive, Holm p 0.53 — not significant at 163 windows (minimum detectable IC ≈ 0.20). Unsigned agreement level: IC −0.002 (nothing). | `conclusion.oscillator` on every run; status upgrades only when the pre-registered rule passes. |
| L-13 | The Nishkarsh Oscillator (all ten read-outs in one series) is a directional read | **UNPROVEN** | Pre-registered (docs/research/NISHKARSH_OSCILLATOR_*.md): IC +0.034, n 138, p 0.35, CI [−0.078, +0.148], 3/6 years positive. Cohesive but not more accurate than its signed-agreement pillar (+0.063 here; +0.091 as the stand-alone oscillator, L-12). | `conclusion.nko` on every run. |

## How a row changes status

1. Run 2.0.0 on the real sheet (Streamlit, or `python -m pipeline run --csv <export.csv> --json run.json`).
2. Read the instrument named in the row — every number comes with its `n`, test statistic and p-value.
3. Update this file **with the run report attached** (commit the JSON next to the change). A row
   moves to PROVEN only on a passed pre-registered rule:
   - **L-03** — at h = 10: HAC t ≥ 2, bootstrap CI excluding 0, ≥ 70% of yearly blocks positive,
     and IC above the own-momentum baseline.
   - **L-04** — net-of-5-bps HAC t ≥ 2 (`EDGE_TRADEABLE_T`) and break-even ≥ 2 × cost.
   - **L-05** — Convergence-Lift one-sided p < 0.05 with ≥ 30 windows per bucket **and**
     out-of-sample IC(conclusion) ≥ IC(Aarambh-only).
