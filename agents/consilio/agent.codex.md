---
title: Consilio in Codex
date: 2026-12-13
status: active
description: How to use the Consilio business development viewpoint in OpenAI Codex or any agent that reads AGENTS.md: a routing line, approval settings for writes outside its own state, and the learning loop without subagents.
---

# Consilio in Codex

Codex has no separate agent registry; a viewpoint is a file the session reads (P03). Add one line to the vault's `AGENTS.md`, in a "Viewpoints" section:

```markdown
- **Consilio** (business development advisor: plan against reality, impact sheets, weekly and monthly plan review, estimates and calibration, strategic frameworks): when a business event should be held against the year's plan, or a strategic decision is on the table, read `PAROS/agents/consilio/CURRENT.md` and `LOCAL.md` next to it, say which version runs, and work by it.
```

Notes:

- The same `CURRENT.md`, `frameworks.md` and `LOCAL.md` serve Claude Code and Codex; nothing is duplicated.
- Consilio writes on its own only into its own state folders. Run Codex in an approval mode that asks before network access and before any write outside them (case-file notes during a trial period, a shared display, anything near the baseline folder).
- Make the baseline folder read-only at the file-system level if your platform allows it; the fingerprint check is the second line of defence.
- Consilio never sends or publishes on any platform; no tool that can send mail, post or pay belongs in its session.
- Learning packets go to `PAROS/agents/consilio/observations/`, the same folder on every platform. With no background worker, run Maestro's `learn-review` on them at the end of the task (read `PAROS/agents/maestro/CURRENT.md`), or at the start of the next session.
