# P11. No "it works" without proof

**Principle.** A process is healthy when a real input actually produces the expected output, not when it is running or when the documentation says it exists. Every automatic process comes with a check on its **output**.

**Why.** The dominant failure in a personal agent system is the **silent failure**: a hook writes nothing for months, an index does not refresh for months, a secret stays in the vault, and nobody notices because nothing signals it.

**Practice.**
- **End-to-end canary:** one run writes a unique marker into a note; the next run looks for it in the search index. If found, writing, file watching, indexing and search all work.
- Weighted checks (1: log only, 2 to 3: alert). Typical: index freshness, the session log is written, no plain secrets in the vault, secrets inventory, frontmatter on new files, the learning cycle runs, backup age.
- **Alert only on state change:** when a check goes from green to red, one line goes into the owner's task list; no repeat while it stays red; on recovery the line is marked.
- No new automatic process without its check.

**Every step, not only every process.** The same rule holds for each step an agent takes.
- **A run that looks successful is not evidence.** No error code, fluent output and "Status: success" prove nothing after a step that tends to fail silently (a write to an external system, a deploy, a transcription, an export, a rename). Read back the actual output before you report it done.
- **A check is a check only if its result is read before the next step.** Run the dry run (or the preview, or staging), read its output, then run the real step as a separate call. Chained into one command, the dry run checks nothing; an agent platform's permission layer may refuse it as a blind apply, and inside a worker it may slip through. When you hand a worker many writes, have it collect them into a file without running them; the main session reads the file, runs the dry run, then applies.
- **Name the independent source.** Recomputing a number from the same data with the same definition only checks the arithmetic. In one case a session confirmed a total with two different formulas, both green, and the total was about 8% off: a partial payment and a credit note were missing, and an earlier session had named both. Before you call a number verified, say what independent source you compared it with, and compare the final figure with the doubts raised earlier in the work. If there is no independent source, say that only the calculation was checked.
- **Re-read a verified claim after a later change.** If a patch landed on the same behaviour after a text was verified, check the claim again against the patched code and tests before you write it down.

**No "it got better" without proof either.** A learning system measures itself, so its own numbers are the easiest to fool (P05).
- **Define progress before you measure it:** the same kind of work done with less of the owner's attention and fewer recurring errors, while quality on a fixed test does not drop. Rule count, total weight, citation counts and acceptance rates are inventory, not progress.
- **Two independent signals, never one.** Call it progress only when at least two indicators move the same way (for example recurring errors per 100 tool calls, how often the owner corrects, rejects or interrupts, and a score on a fixed test set with hidden cases), on every machine, and none gets worse. If friction falls while the owner's own judgement gets worse, suspect the metric (Goodhart). In one vault, friction halved in a week; it was not evidence, because the noise filter had changed, a hook had been silent for twelve days and the work mix varied. Thresholds are proposals until measured.
- **A change of method breaks the trend.** When the metric's code or definition changes, mark the break in the history and show the old and the new number side by side once; never read the jump as progress. On the day one vault tightened its "applied" and "not effective" definitions, the same data gave about 66% applied instead of about 14%, and 23 ineffective rules instead of 42. Version the metric code, keep the raw transcripts so the past can be recomputed, and do not let the learning cycle decide its own yardstick.
- **Break down by machine before you conclude.** A pooled ratio can move the opposite way from every part: one rule's violation rate rose overall while it fell on both machines, because the machine with the higher rate did a larger share of the work. A threshold is better set from the data's own gap than guessed: the "not effective" cut at 85% adherence sat in an empty band between the rules that were clearly followed and those that were not.
- **Run the comparison once with no intervention.** Before you compare groups of rules (an experiment, before and after), run the same split over a period with no change. That blind run gives the noise band; judge only outside it. In one three-arm test (rules loaded, rules removed, rules removed but recalled by a hook at the moment of the situation), the blind run over the previous two weeks already showed about 8 percentage points between arms. Compare each rule with itself before and during, never with a window that starts before the rule existed, and take the median per arm.
- **Before you say a reminder does not work, check that it fires.** Break the numbers down by machine and session, and try the hook on that machine: a silent hook looks exactly like an ineffective rule.

**Check.**
- Run the health checks; if there are none, that is the finding.
- Pick the last three things an agent reported as done: was the actual output read back?
- Pick the last number an agent called verified: what was the independent source?
- Does your learning report show where its metric changed, and does it break numbers down by machine?

**Adopt.**
1. Start with three checks: canary, index freshness, plain secrets. Run them every few hours (kit: `kits/health`).
2. Put the step rules into the vault's entry file (read back the output, dry run and apply as separate steps, name the independent source), and once the learning loop measures itself, write down the definition of progress and the noise band before you report trends.
