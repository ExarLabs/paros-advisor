---
title: Consilio LOCAL
date: YYYY-MM-DD
status: active
description: Personal settings for the Consilio viewpoint in this vault, with made-up example values: the plan year and baseline location, the plan engine and state folders, the case-file tool, revenue types and paths, thresholds, the trial period and cadence. No secrets, no individual pay.
---

# Consilio: local settings

> Copy this file to `LOCAL.md` next to the adopted `CURRENT.md` and replace the example values with yours. Identifiers and preferences only: **never a password, token, key or individual pay**. `CURRENT.md` reads this file; updates from the PAROS reference never touch it.

## Plan

| Setting | Value |
|---|---|
| Plan year | 2027 |
| Currency | EUR, without VAT, on an accrual basis (the books show cash separately) |
| Baseline folder | `Areas/Strategy/Plan/baselines/` (read only for Consilio) |
| Accepted baseline | `baseline-2027-v1.0.json` |
| Fingerprint log | `Areas/Strategy/Plan/baselines/README.md` (one line per version: file, SHA-256, date, accepted by) |
| Owner of the baseline | the owner; a new version is accepted only by their explicit sentence |
| Paths | floor, target, rocket |

## Engine and state

| Setting | Value |
|---|---|
| Plan engine | `Areas/Strategy/Plan/engine/plan.py` (commands: `run`, `impact`, `sens`, `compare`, `verify`, `ledger`, `event`, `calib`) |
| State folder | `Areas/Strategy/Plan/state/` (event log, forecast log, risk register, tool gaps) |
| Weekly sheets | `Areas/Strategy/Plan/weekly/` |
| Monthly sheets | `Areas/Strategy/Plan/monthly/` |
| What-if folder | `Areas/Strategy/Plan/what-if/` |
| Machine name for log shards | `laptop` (each person and machine has its own) |
| Live forecast display | none yet (optional: a dashboard page refreshed at the end of each cycle) |

## Case files

| Setting | Value |
|---|---|
| Case-file tool | the vault's case-file skill (P13) |
| Inference note title prefix | "Business reading:" |
| Actor name on notes | "consilio (owner)" |
| Decision record for the plan | the plan's own case file, `CASE-0001` |

## Revenue types

| Type | Counted in | Example unit price |
|---|---|---|
| Web shop | units | 4 000 + 250 a month |
| Business software rollout | units | 20 000 |
| Automation project | units | 8 000 |
| Training | amount | monthly plan amount |
| Retainer (largest client) | amount | monthly plan amount |

## Thresholds (review after two weeks)

| Threshold | Value |
|---|---|
| Materiality | 2 000 |
| Large decision | 10 000 |
| Case-file notes per week | 15 in total |
| Estimate questions per week | 7 (5 weekly, 2 on impact sheets) |
| Notes per case file | 1 every 7 days; exceptions: a loss above the large-decision threshold, a change at the largest client, a capacity change |
| Price note | offer price differs from plan by more than 15% |
| "Why" round | 25 points |
| Rule proposal | 8 resolved questions per category |
| Coverage colors | green above 90%, yellow 70 to 90%, red below |

## Trial period

- From 2027-01-04 to 2027-01-31: every case-file note needs a dry run and the owner's yes.
- At the end the owner compares the metrics (accuracy, noise, usefulness, calibration) and decides: keep, narrow, or retire.

## Cadence

| Mode | When |
|---|---|
| impact | after news |
| weekly | Monday, started by the owner |
| monthly | days 7 to 10 of the month, after the books close |
| calib | inside weekly and impact |
| retro | once, from 2026-10-01 |
| ask | on request |

No scheduled task until the owner says yes.
