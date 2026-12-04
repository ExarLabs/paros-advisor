---
name: plain-language
description: Plain-language answers by the writing rules of ASD-STE100 (Simplified Technical English): short sentences, one instruction per sentence, active verbs, the condition first, one word for one meaning, no semicolons, no telegraph style. Use it whenever the person asks for a simpler or clearer explanation, says they do not understand, asks what an agent did so they can check it, or wants a report or status that is easy to read. Also offer it yourself after a complex explanation. Works in any language. Trigger phrases - "explain it simply", "in plain language", "I don't understand", "what did you do, clearly", "make it easier to read", "ELI5", "STE", "Simplified Technical English".
---

# plain-language

Thin entry (PAROS P04). The knowledge lives in a live definition; this file only finds it.

1. Locate the live definition, first match wins:
   - where the vault entry file (`AGENTS.md` or `CLAUDE.md`) says skills live: `<skills folder>/plain-language/CURRENT.md`;
   - `<vault>/PAROS/skills/plain-language/CURRENT.md`;
   - the PAROS reference copy: `<paros repo>/skills/plain-language/CURRENT.md`.
2. Read it in full, and the `LOCAL.md` next to it if present. Read its `version:` field.
3. Report one line before working:
   - from the vault: `Running plain-language v<X> from your vault`;
   - from the reference copy: `Running plain-language v<X> from the PAROS reference, not yet adopted`.
4. Follow it. Its `## Constitution` always wins.
5. If the person corrects the result, write a learning packet to the skill's `observations/` folder (P05).
