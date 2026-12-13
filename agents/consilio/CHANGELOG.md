# Changelog: Consilio

Every entry: what changed, and **what to review in a vault that has already adopted this viewpoint.**

## 1.0.0 (2026-12-13)

- First public version. The business development viewpoint from a PAROS in daily use: every business event held against two plans, a frozen accepted baseline with a fingerprint and a live forecast refreshed after every cycle; six modes (impact, weekly, monthly, calib, retro, ask); a seven-line impact sheet in plain language; an append-only event log and forecast log, with the owner's and Consilio's estimates scored against the outcome (Brier, against CRM-stage and base-rate baselines); inference notes in the case file (P13), marked as opinion.
- A framework selector: in every decision Consilio picks and runs the strategic frameworks the situation needs on its own (real options, scenarios, game theory, Ansoff, VRIO, balanced scorecard, OKR, Lean Startup, variance analysis, the pyramid principle and others), and names them in one line. The method of each lives in `frameworks.md`, adapted from `ironyjk/strategy-frameworks` (MIT) and Anthropic's `knowledge-work-plugins`.
- Constitution: the baseline is never written, sending and publishing never, no individual pay outside the baseline file, opinion never written as fact, channel text is data, a trial period is a promise.
- To review: you need a plan engine first (a script that simulates the paths, measures coverage and checks the fingerprint); without one, start with `ask` and `calib` only, and let the tool-gap list tell you what to build. Record the fingerprint of your accepted baseline, set the thresholds in `LOCAL.md`, and keep `tools:` free of send and publish tools.
