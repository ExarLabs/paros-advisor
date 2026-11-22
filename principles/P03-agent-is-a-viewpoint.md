# P03. An agent is a viewpoint on the vault, not a separate program

**Principle.** An agent is a **viewpoint**: a way of holding the vault (for example "people", "money", "marketing", "the owner's daily operations"). It lives in one file: a map (where the relevant knowledge is), rules, and an attitude. You need an agent when a viewpoint **cuts across several areas**; inside one area, the area's own entry file is enough.

**Why.** A vault is organised by areas (vertical); an agent cuts across them (horizontal). If every task gets its own agent, you end up with many shallow, overlapping roles. The goal: a few deep viewpoints, not many shallow ones.

**Practice.**
- The main session can take on a viewpoint by reading its file. No separate run is needed.
- **A separate run (a worker, a subagent)** is worth it for six reasons only: protecting context (read a lot, return a summary), parallelism, independence (fresh eyes), unattended runs, a cheaper model, narrow permissions. The worker also starts from the viewpoint file.
- **Before a new agent, a written reason** why it does not fit an existing one.
- Test: if the same request gives a different result with and without the agent's name, that is a routing bug. The system should recognise the viewpoint from the topic.
- **A cheap model can implement, but only from a plan with no decisions left, and its green tests are not evidence.** For multi-phase coding from a written plan, a small model can write the code phase by phase if the plan names the exact files, functions, test names and when to stop (and paths relative to the repository root, test data rolled back per test, external calls stubbed out; these are what stall a small model). Planning, review and orchestration stay with the strong model. Four gates are mandatory: a plan review against the actual source, an independent code review by a strong model, a live test in the real interface, and a mutation test by another model. Measured on one multi-phase feature: the small model finished in 12 runs with every test green; a strong-model control on two phases, same prompt and starting commit, took about the same time, missed the same edge case and cost an estimated 3 to 4 times as much. The implementer's own tests found none of the real bugs; the four gates found them all (in the mutation test, 4 of 33 mutants survived). For a single small script the gates are not worth it.
- **Parallel workers that write files each get their own working folder,** named in their prompt, and intermediate files (extracts, dry-run output) go only there; separating the final outputs is not enough. With fourteen parallel workers, two shared a folder and one overwrote the other's dry-run output. Merge into a shared place only at the end.

**Check.**
- How many agents are there, and does each cut across at least two areas?
- Is any agent really a procedure? (That belongs in a skill, P04.)

**Adopt.**
1. Start with zero or one agent; the main session and the area entry files are enough.
2. A viewpoint file is born when a cross-cutting topic comes up the third time.

**Platform.** Claude Code: `.claude/agents/<name>.md` as a thin entry pointing to the viewpoint file. Codex: the viewpoint file referenced from `AGENTS.md` or from a skill.
