# Changelog: plain-language

Every entry: what changed, and **what to review in a vault that has already adopted this skill.**

## 1.0.0 (2026-12-04)

- First public version, from a skill in daily use since late November 2026. The writing rules of ASD-STE100 Issue 9 (words, noun groups, verbs, sentences, instructions, descriptions, warnings, punctuation and word count), in our own wording with section numbers, adapted to answers and reports.
- Used on request (a simpler explanation, a check of what an agent did, an easy-to-read report) and offered by the agent once after a complex explanation; plain language can become the person's default with their yes.
- Recipe and spice split: language-specific notes (word count, passive and impersonal forms, noun chains, form of address, limits) live in `LOCAL.md`. `LOCAL.example.md` carries a worked example for Hungarian.
- `ste_check.py`: long sentences (20 words for instructions, 25 for descriptions), paragraphs over six sentences, semicolons, telegraph arrows, em dashes and double hyphens in prose (code is ignored), passive and noun-chain hints for English and Hungarian. Standard library only.
- Constitution: meaning, numbers, names, quotes and code unchanged; sources never rewritten; plain language never hides a risk or a gap.
- To review: copy `LOCAL.example.md` to `LOCAL.md` and write a section for your language.
