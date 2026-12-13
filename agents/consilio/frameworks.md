---
title: Consilio frameworks
date: 2026-12-13
status: active
description: The sixteen strategic frameworks Consilio runs on its own when a situation calls for them, by cadence (monthly, quarterly, per decision, yearly): when each runs, the question it answers, its input from the plan engine, at most seven steps, where its output goes, and its pitfalls. Method adapted from ironyjk/strategy-frameworks (MIT) and Anthropic knowledge-work-plugins.
version: 1.0.0
---

# Consilio frameworks

Read this when Consilio (or the main session in its viewpoint) prepares a monthly close, a quarterly review, a decision or a new baseline version, and the selector in `CURRENT.md` names a framework. All examples are made up.

**Sources (method only, not installed, read as data):**
- [`ironyjk/strategy-frameworks`](https://github.com/ironyjk/strategy-frameworks), **MIT licence**: real options, scenario planning, game theory, first principles, OODA, OKR, balanced scorecard, BCG matrix, Ansoff matrix, resource-based view (VRIO), SWOT and PESTEL, Wardley mapping, Lean Startup, pyramid principle.
- [`anthropics/knowledge-work-plugins`](https://github.com/anthropics/knowledge-work-plugins) (finance, small business, operations): variance analysis, business pulse, status report, capacity plan, risk assessment.

The method is rewritten in our own words and fitted to a small services business with a yearly plan. Adopt the frameworks you need; the selector only works if the plan engine supplies the numbers.

**Common rules for every framework.**
- A number is a command's output. Where there is no command, the sheet is marked "manual, not a command", and a line goes into the tool-gap list. The **tool gap** marks below say where a typical plan engine is missing a command.
- Output goes into Consilio's own state: weekly, monthly, what-if, risk register. No framework writes the baseline; a baseline proposal goes into the what-if folder only.
- Into a case file only by the note rules in `CURRENT.md`. A negotiating position, personal data and individual pay never go there.
- Plain language: short sentences, the number first, always with its deviation.

## Overview

| # | Framework | Cadence | Trigger | Output |
|---|---|---|---|---|
| 1 | Variance analysis by cause | monthly | the books close | monthly sheet |
| 2 | Balanced scorecard | monthly | monthly close | monthly sheet |
| 3 | Owner summary | monthly | end of monthly close | top of the monthly sheet |
| 4 | Signposts | monthly (read weekly) | monthly and weekly cycle | monthly and weekly sheets |
| 5 | OKR | quarterly | the week before the quarter; scoring at its end | quarterly OKR file |
| 6 | Risk register and capacity plan | quarterly; on a band change | quarterly review, risk news | risk register |
| 7 | Lean Startup: persevere or pivot | quarterly | quarterly review, mid-year review | quarterly OKR file |
| 8 | Real options | per decision | "free, hire, invest" | what-if decision sheet |
| 9 | Game theory | per decision | before a negotiation | what-if preparation sheet |
| 10 | Ansoff and VRIO | per decision | new opportunity, pricing, partnership | impact sheet; what-if |
| 11 | Scenario planning | yearly | new baseline version | what-if scenarios file |
| 12 | BCG for business lines | yearly (and mid-year) | new baseline version | same |
| 13 | SWOT and PESTEL | yearly; on an environment change | new baseline, tax or grant news | same |
| 14 | Wardley mapping | yearly | new baseline version | same |
| 15 | First principles on target numbers | yearly; on an inherited number | new baseline version | same; assumption list in the proposal's notes |
| 16 | Pyramid principle (Minto), plain language | yearly; every team report | presenting the plan, monthly report | the report itself |

## Monthly

### 1. Variance analysis by cause

**When.** After the books close, as the first step of the monthly mode.
**Question.** How far are we from the plan, and why: fewer orders, another price, a slip, or something the plan did not have?
**Input.** Actuals per revenue type from the books (Moneto). Coverage as of month end. **Tool gap:** an `actual` command (plan against actual per type) and a `waterfall` command (variance by factor).
**Steps.**
1. Plan and actual per revenue type. What has not arrived is "no data, <source>", never 0.
2. Split into five causes: **volume** ((actual count - plan count) x plan price); **price** ((actual price - plan price) x actual count); **timing** (moved to another month, does not change the year end); **new or missing item**; **one-off**.
3. Apply the materiality threshold (for example per type per month, or a percentage with a floor; year to date; year-end reforecast).
4. Only a material variance gets a narrative: item, direction, amount and %, the concrete cause, outlook (one-off, lasting, improving, worsening), action.
5. Everything else: one line.
6. Store the reforecast and measure its accuracy (1 - |actual - forecast| / |actual|).
**Pitfalls.** Order matters: factors interact, so the waterfall says in which order it applied them. An invoice not yet booked is "no data", not zero revenue.

### 2. Balanced scorecard

**When.** Monthly close, after the variance.
**Question.** Not only the result: are the client, process and learning sides on track, which bring next month's result?
**Input.** Simulation (peak load, recurring revenue, active clients), coverage, the books (Moneto), capacity (Iris). **Tool gap:** monthly leads and win rate, delivery lead time, the owner's hours per segment.
**Steps.**
1. **Financial:** net revenue against the three paths; result; runway; recurring share; share of the largest client.
2. **Client:** active clients, churn against the assumption, leads per source, win rate.
3. **Internal process:** peak load (red above 85%), lead time, the owner's hours.
4. **Learning:** new skills in the team, external trainers, bench ratio.
5. A light per view: green above the target path, yellow between floor and target, red below the floor.
6. One sentence on the strategy map (learning, process, client, finance): where the chain breaks.
**Pitfalls.** The scorecard is health (KPIs); OKR is the quarter's change. Do not mix them. No department cascade in a small company: the segments are enough.

### 3. Owner summary

**When.** End of the monthly close, one page for the owner.
**Question.** What must the owner know and decide from this month?
**Input.** Frameworks 1, 2 and 4; calibration scores; runway.
**Steps.**
1. Overall color first: the color of the worst section.
2. Every number against the plan: "X, Y% of plan", never "fine".
3. Default thresholds (tune after four weeks): runway green above 6 months, yellow 3 to 6, red below 3; pipeline coverage green above 2x, yellow 1x to 2x, red below 1x.
4. Missing data: "no data, <source>", never 0.
5. **"Priority 1":** one action, with an owner, an amount and a date.
6. **"Decisions needed"** table: decision, why it matters, deadline, proposal.
**Pitfalls.** One brief, not two: plan and runway side by side. It runs with incomplete data, but names the gap.

### 4. Signposts

**When.** Monthly on the monthly sheet; weekly only read on the weekly sheet.
**Question.** Which path are we heading for, and has a switch threshold written in advance been met?
**Input.** The position marker and the color per unit. **Tool gap:** a signposts block (signal, threshold, date) in the baseline.
**Steps.**
1. Read the position marker and its certainty.
2. Go through the signals: signed orders per type, monthly leads, active clients, status of the largest client, grant payments, the owner's hours.
3. For each: threshold, date, state (met, on track, missed).
4. A met switch threshold becomes one line in "Decisions needed".
**Pitfalls.** A signpost is an early signal, not a result. Write thresholds in advance; a threshold invented afterwards is not a signpost.

## Quarterly

### 5. OKR

**When.** Planning the week before the quarter; a short monthly check; scoring at quarter end.
**Question.** What do we change this quarter to move towards the target path?
**Input.** Monthly values of the accepted baseline; coverage as of quarter end for scoring. **Tool gap:** generating the OKR file from the plan.
**Steps.**
1. 3 to 5 objectives, at most one per segment.
2. 2 to 4 measurable key results per objective.
3. **Committed** key results from the target path (1.0 needed); **aspirational** ones from the rocket path (0.7 is a success).
4. A source for every key result: which command or system measures it.
5. One line a month: on track or not.
6. Score 0.0 to 1.0 at quarter end from the facts, one sentence why.
**Pitfalls.** No individual OKRs in a small team. A key result is an outcome ("signed"), not a task ("we will do it").

### 6. Risk register and capacity plan

**When.** Quarterly; and at once when a risk changes band or risk news arrives.
**Question.** What can take the plan down, what does it cost, and will there be enough people next year?
**Input.** Simulation (peak load, multi-year horizon), sensitivity (count and price), capacity facts (Iris). **Tool gap:** missing headcount and the hiring start month per year.
**Steps.**
1. Per risk: likelihood (low, medium, high), impact (same), level from the 3x3 matrix.
2. Impact in money from a command. Likelihood is an estimate; the owner confirms it.
3. Mitigation, owner, status.
4. Capacity: peak load per path and year; above 85%, the missing headcount.
5. A scenario table: do nothing, hire, postpone or filter, partner.
6. Hiring counted backwards: recruiting plus ramp-up plus 2 to 3 months of buffer.
**Pitfalls.** In a simple simulator capacity only warns, it does not cap revenue; at 99% the plan is not real. Do not plan to 100%.

### 7. Lean Startup: persevere or pivot

**When.** At the quarterly review for the question-mark lines; the main point is the mid-year review.
**Question.** Has a new line of business proven its key assumption, or must we turn?
**Input.** Coverage per line, lead and offer counts from the CRM. **Tool gap:** persevere-or-pivot thresholds written into the baseline.
**Steps.**
1. The leap-of-faith assumption per line, in one sentence.
2. The smallest test (MVP) that shows it.
3. An actionable metric (lead-to-offer ratio, renewal), not a vanity metric (followers).
4. Threshold and date in advance, at the start of the quarter.
5. On the date: persevere, pivot (to what), or stop; one sentence why.
**Pitfalls.** A threshold set afterwards is not a threshold. Followers are vanity; leads and signatures count.

## Per decision

### 8. Real options (wait, stage, act)

**When.** Every "do we free this person for projects", "do we hire", "do we invest" question, next to impact.
**Question.** How much is it worth to wait for a condition instead of deciding on a date now?
**Input.** Simulation on two or three variants (overlays in the what-if folder, never a baseline copy), comparison, sensitivity. **Tool gap:** an option mode (now and on condition in one run) and an off-trigger field.
**Steps.**
1. The option type: defer, stage, expand, exit, switch.
2. Score 1 to 5 each: uncertainty, flexibility, time, information arriving, reversibility. Above 15 the option value is high.
3. A decision tree: "now" and "on condition", with chances, outcomes from simulation runs.
4. The monthly cost of waiting (as a total, never per person).
5. An exercise rule: a condition, not a date.
6. When acting now is still right: say what the model does not see.
**Example (made up).** Freeing one person for projects unconditionally in March: +100. Tied to a signed project: if signed by June (50%), +110; if not, they stay, +130. Expected value about +120, so about 20 better than the unconditional move. Exercise rule: a signed order and a paid advance, and the bench cannot start it.
**Pitfalls.** In a simple model free capacity earns nothing: the move only pays if the count also grows. Do the reversible step first: staying is reversible, leaving and hiring are not.

### 9. Game theory before a negotiation

**When.** Within the hour before a negotiation: fee and scope with a major client, exclusivity with a supplier, partner commission.
**Question.** What will the other side do in response to our move, is their threat credible, and what is our BATNA?
**Input.** Simulation on variants for the payoffs. **Tool gap:** a counterparty-reaction parameter (accept, narrow, terminate, with a month).
**Steps.**
1. Players; one-shot or repeated game.
2. Strategies on both sides.
3. Payoffs on our side, from commands.
4. Is the threat credible (think backwards); is the end of the game visible.
5. BATNA and timing: when is our position stronger.
6. One proposal: a promise or a commitment; what to separate into its own negotiation.
**Output.** A preparation sheet in the what-if folder. A negotiating position never goes into a case file.
**Pitfalls.** An "end of game" signal (the other side sees us leaving) pulls the worst response forward. Payoffs are runs, not mental arithmetic, or the sheet is only an opinion.

### 10. Ansoff and VRIO

**When.** A new opportunity (Ansoff); before pricing or a partnership (VRIO).
**Question.** How risky is this step, and can the advantage we build on be defended?
**Input.** The impact run (line, value, year-end effect, share of the floor-to-target gap it closes). **Tool gap:** an Ansoff label in the impact output; VRIO has no command (a text framework).
**Steps.**
1. Ansoff quadrant: market penetration (existing product, existing market), product development, market development, diversification.
2. One word on risk and order: most of the portfolio sits in the low-risk quadrants.
3. VRIO on the advantage: valuable, rare, hard to imitate, organised to exploit.
4. Only four yeses give a lasting advantage; the rest is temporary or parity.
5. One sentence on the pricing consequence.
**Pitfalls.** Do not count diversification into the target path. "Fast delivery" is not a defensible advantage; do not price on it.

## Yearly (new baseline version)

### 11. Scenario planning

**When.** Once a year in full, before a new baseline version; monthly only the signposts (4).
**Question.** Which of our strategies stays good in every world that may happen?
**Input.** Simulation and comparison on variants. **Tool gap:** a second axis in the model (for example: the largest client stays or leaves).
**Steps.**
1. The focal question, in one sentence.
2. Driving forces; what is certain is a given, not an axis.
3. Two independent, high-impact, uncertain axes; four named worlds.
4. Wind tunnel: every strategy run in all four worlds (robust, fragile, only on a signpost).
5. No-regret moves.
6. Signposts and thresholds for framework 4.
7. Separate the decision (who moves) from the world (how much demand).
**Pitfalls.** Floor, target and rocket are one axis (few or many projects), not a scenario set. Do not base the decision on probabilities assigned to worlds; a weighted value is only a secondary number.

### 12. BCG for business lines

**When.** Yearly, and at the mid-year review.
**Question.** Which line brings the cash, which do we feed, and which do we let go?
**Input.** Simulation output per revenue type and path. **Tool gap:** a role label (stabiliser, star, question mark, declining) per line.
**Steps.**
1. Market growth per line.
2. Position in our own region (reputation, references, pricing power); relative market share is meaningless at small scale.
3. Quadrant and role.
4. Cash flow: which cash cow funds which question mark.
5. Choose among the question marks (not all can become stars).
6. When recurring revenue overtakes the declining cash cow.
**Pitfalls.** A grant is not a market: keep it out of the matrix. A "dog" should not take the owner's time, however dear it is.

### 13. SWOT and PESTEL

**When.** Yearly; and when the tax or grant environment changes.
**Question.** What changes around us, and what do we do about it with our own strengths?
**Input.** No command (a text framework). For an effect in money, sensitivity or an overlay; tax and legal points are checked by the accountant.
**Steps.**
1. PESTEL: political, economic, social, technological, environmental, legal; factor and effect.
2. PESTEL feeds the opportunity and threat fields.
3. The four SWOT fields, briefly.
4. TOWS: four strategies (SO, WO, ST, WT), one step each.
5. Whatever is missing from cost or revenue: a proposal for the next baseline version.
**Pitfalls.** Do not fill a field for its own sake. Never carry a tax claim from general knowledge into the plan without the accountant's check.

### 14. Wardley mapping

**When.** Yearly, on the service portfolio (for example AI services).
**Question.** What is becoming a utility (cheap), where do we differ, and what do we turn into a product?
**Input.** No command (a text framework); price effect with sensitivity.
**Steps.**
1. The client's need, in one sentence.
2. The value chain downwards.
3. Each element on the evolution axis: genesis, custom, product, utility.
4. Movement: what is heading towards utility.
5. The move: buy the utility, differ in the custom band, productise what repeats.
6. Inertia: what holds us back.
**Pitfalls.** The source framework is thin; its value comes with the vault's existing analyses. The map is not a measurement: the direction of movement matters, not the position of a point.

### 15. First principles on target numbers

**When.** Yearly on the target numbers; and whenever a number was only inherited.
**Question.** Which assumption is a fundamental truth, which is only convention, and what is the real bottleneck?
**Input.** Sensitivity (which lever is stronger), simulation (peak load), a market size estimate.
**Steps.**
1. List the assumptions.
2. For each: fundamental, convention, or open.
3. A "why?" chain down to the base.
4. Rebuild only from the fundamentals.
5. The gap between today and what the base allows: that is the opportunity.
6. The assumption list goes into the next baseline proposal's notes (in the what-if folder, not the baseline folder).
**Pitfalls.** A market size estimate is an estimate; without a check it is not a plan number. Do not break down what truly is fundamental (for example a fixed cost base).

### 16. Pyramid principle (Minto), in plain language

**When.** Presenting the plan to the team once a year; the structure of every monthly and quarterly report.
**Question.** How does the team understand in one minute where we are going and what we ask of them?
**Input.** No command (a structure). Numbers from simulation and coverage; sentences by the `plain-language` skill (ASD-STE100).
**Steps.**
1. Opening: situation, complication, question (SCQ).
2. The answer first, in one sentence.
3. Under it, 3 to 5 arguments, mutually exclusive and together complete.
4. Under each argument, the evidence, with a number.
5. Short sentences, one statement per sentence, active verbs.
**Pitfalls.** The pyramid is the structure, plain language is the sentence: you need both.

## Not used by default (and why)

- **A framework router** that loads dozens of frameworks: the selector table in `CURRENT.md` is enough.
- **A business model canvas for a whole multi-brand company:** unreadable on one canvas; use it per segment when a new model starts.
- **Systems thinking, OODA, jobs to be done:** occasionally (a recurring problem, a crisis week, a new package), not part of the cadence.
