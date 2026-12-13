# Changelog

Every entry: what changed, and **what to review in a vault that has already adopted PAROS.**

## 0.25.0 (2026-12-13)

A business with a yearly plan hears news every day: an offer signed, a deal lost, a client that shrinks, a person who becomes free. Each one moves the year a little, but nobody says how much until the year is over. A seventh viewpoint asks one question about every piece of news: what does this mean for the plan?

- **New agent `consilio` 1.0.0, the business development advisor:** two plans that are never mixed (a frozen, accepted baseline protected by a fingerprint, and a live forecast refreshed after every cycle); six modes (impact, weekly, monthly, calib, retro, ask); a seven-line impact sheet in plain language; an event log and a forecast log where the owner's and the agent's estimates are written down first and scored against the outcome; inference notes in the case file (P13), marked as opinion; a permission table (on its own, only with a yes, never).
- **A framework selector:** in every decision the agent picks the strategic frameworks the situation needs and runs them without asking (real options, scenarios, game theory, Ansoff, VRIO, balanced scorecard, OKR, Lean Startup, variance analysis, the pyramid principle and others). Their method lives in `agents/consilio/frameworks.md`, adapted from `ironyjk/strategy-frameworks` (MIT) and Anthropic's `knowledge-work-plugins`.
- **Maestro 1.1.1:** one routing row for Consilio. The plugin ships seven agents.
- To review: adopt Consilio only if you keep a yearly plan and a script that can simulate it; without the script, start with `ask` and `calib` and let the tool-gap list grow the engine. If you adopt it, add `consilio` to every allow-list that names agents.

## 0.24.0 (2026-12-04)

A person can only check what they understand. Agent answers are often correct but too dense to check quickly, so the person starts to trust instead of check. The aircraft industry solved the same problem for maintenance manuals with ASD-STE100, Simplified Technical English; its writing rules work for agent answers too, in any language.

- **New skill `plain-language` 1.0.0:** answers by the ASD-STE100 writing rules (in our own wording, with section numbers): the answer first, short sentences, one instruction per sentence, active verbs, the condition first, one word for one meaning, no semicolons, no telegraph style. Language-specific notes live in `LOCAL.md`, with a worked Hungarian example. Ships `ste_check.py` (standard library only).
- **The advisor uses it and offers it** (`AGENTS.md`, "Adapt to their curiosity"): on request, and once per topic after a complex explanation when the person seems unsure; it can become the person's default with a yes. It never hides a risk or an unchecked claim.
- To review: if you review a lot of agent work, adopt `plain-language` and add one line to your vault's entry file: "When I ask for a simpler explanation, or must check what you did, answer by the plain-language skill."

## 0.23.0 (2026-11-22)

Four weeks of daily use since 0.19.0 asked a harder question than "does the loop learn": does what it learns act, and how would we know? The answers moved several principles. A learned rule loaded at the start of a session acts weakly; a rule that acts at the moment of the action works. Numbers a learning system reports about itself are the easiest to fool. And in shared work, the news goes to an agent before it goes anywhere else.

- **P05, a lesson is a signal with a fate** (proposal, under test): remove the cause, act from code at the moment of the action, go into the skill or the knowledge base, join a small always-loaded core, or wait and be archived. A strong model proposes the fate daily; code applies it; overrides are counted. To review: measure how much learned text your vault loads into every session, and how many rules act from code; nothing to change yet.
- **P05, a rule ledger:** applied and violated, counted per rule. A violation means the rule is not being followed (answer: a reminder, a block, a better signal pattern), not that it is wrong; only harm points to retirement. Run it in shadow mode first. To review: if you run `kits/cognition`, list your strong rules that were never seen applied.
- **P05, plasticity:** a size budget per live definition (a ratchet for files already above it), weekly growth by source, a soft gate that warns and proposes a verbatim move, never compression. Rules are short and trigger-first, with a ceiling. Everything that enters learning passes a secret redactor. To review: check the size of your largest skills and agents, and whether your learning stores can receive a secret from a transcript.
- **P11, every step, not only every process:** a run that looks successful is not evidence; a dry run is a check only if its output is read before the real step, in a separate call; a verified number names its independent source; a verified claim is re-read after a later patch. To review: add the three step rules to your vault's entry file.
- **P11, no "it got better" without proof:** progress defined before it is measured, at least two independent signals on every machine, a marked break when the metric changes, a breakdown by machine before any conclusion, and a blind run with no intervention to set the noise band before comparing groups of rules. To review: if your learning report shows trends, mark every change of its metric code in the history.
- **New P13 (proposal), agent first, the case file comes first:** people tell an agent, the agent records the news in the matter's case file with its source, then carries it to the shared tools; safe facts on their own, state, money and contracts only with a yes; a daily reconciliation round. To review: nothing to adopt unless you share tools with others; then start with one kind of matter.
- **P00:** a refusal by the permission layer is a boundary, never a detour (hand the owner the one-line command instead); an unattended process that writes runs on an allowlist, and its guard fails closed. To review: look at what your scheduled agents may do, and whether their guard refuses what it cannot parse.
- **P12:** one job, one system (take stock of what exists, including a colleague's work, before you build); after a context compaction, re-anchor on the person's verbatim messages, because the summary rephrases them; fetch before you survey or build in a shared repository. To review: if your agent platform compacts long sessions, consider a session-start hook that restores your own messages.
- **P03:** a cheap model may implement from a plan with no decisions left, behind four gates (plan review, independent code review, live test, mutation test), measured on one multi-phase feature; parallel workers each get their own working folder. To review: if you delegate coding to a smaller model, add the four gates to your plan template.
- **P08:** your own agent first, the shared team agent for round-the-clock and scheduled work and as the fallback; write down where an agent got stuck in that system's recipe note at once; a guarded exception for shared skills that update themselves from learning. To review: when a task works only through a shared agent, treat it as a gap in your own.
- **`wisdom/field-lessons.md`:** F-52 to F-55 (find the readers of a command's output before changing it, install a missing tool instead of working around it, search code after a rename, read with the editing tool before editing). To review: nothing to adopt.

## 0.22.0 (2026-11-21)

A vault written by two machines and a scheduled cycle lost writes: the file sync keeps the last write, and a plain read-modify-write drops what the other writer added. Anthropic's talk on production agent memory (AI DevCon 2026) names the fix: hash before you draft, hash again before you write.

- **New `kits/learn-merge/safe_write.py`:** optimistic locking for the shared knowledge store. A write goes through only if the file is unchanged since it was read, and it is atomic; a local lock outside the vault serialises processes on one machine.
- **`learn_merge.py`:** every read and write goes through it; on a conflict the operation starts over from a fresh read (at most three times), the log row is retried on its own so a rule never goes in twice. New `hash <file>` command and `--expect-hash`: a reviewer passes the hash of the text it drafted from, and a stale proposal is refused without writing.
- **`kits/cognition` render:** skips a target that changed meanwhile; the next render catches up. Works without the learn-merge kit too (plain writes then).
- **New test** `kits/learn-merge/test_safe_write.py`: stale hash, a concurrent write with retry (the other write survives, the rule goes in once), `--expect-hash`, held and abandoned locks.
- To review: if you adopted the learn-merge or cognition kit, copy `safe_write.py` next to `learn_merge.py`, take the new `learn_merge.py` and the `read_raw`/`write_raw` of `cognition.py`, and run the test. If your reviewer agent drafts changes, have it record `learn_merge.py hash` when it reads the target and pass `--expect-hash` when it applies.

## 0.21.0 (2026-11-04)

An index that agents do not ask is worth nothing. Measured in a real vault with a working, minutes-fresh index of several thousand notes, over 30 days: the Grep tool ran about three times as often as the index search, although the entry file said "index first".

- **New `kits/search/search_hook.py`:** a Claude Code `PreToolUse` hook on the Grep tool. When a Grep looks like a plain knowledge question (words, not code and not a regex) and the index has not been searched in the last ten minutes, it stops the first such Grep and gives the agent the exact search command; the same Grep goes through on the second try, and code searches are never touched. Every decision is logged to `~/.paros/logs/search_hook.jsonl`, so the effect can be measured. On any error it lets the Grep through.
- **`kits/search/search.py` 0.2.0:** leaves a timestamp after each run (`~/.paros/state/search_last_run`), which is how the hook knows the index was just searched.
- **Keeping the index fresh:** the kit README now names a file watcher as the freshest option, next to the scheduled run.
- **P06** gains one practice line (a written rule is not enough; the hook acts at the moment of decision) and one check (how often the agent greps for a knowledge question instead).
- Skill names: the reference skill is called `search` (English), whatever the vault's language.
- To review: if you have an index, replace `search.py`, add `search_hook.py` next to it, and register the hook in `.claude/settings.json` (snippet at the top of the file). After a week, compare the hook's `deny` lines with your search runs.

## 0.20.0 (2026-11-03)

- **New playbook `connect-google-chat`:** your own Google Chat as a personal knowledge source, and optionally a gated way to send in your own name. User OAuth works with a personal Gmail account too (a personal-use app, interactive features off, an "unverified app" warning, seven-day tokens while in Testing); a separate token only for Chat; full-text search done locally, because the Chat API has none; an archive kept as text in the vault with the binaries outside it, voice messages transcribed and attachment text inline; an incremental update that writes a delta file of what is new, the input for recording decisions and news with their source; a lock so only one machine writes the archive at a time. Sending is a preview by default, the yes comes only from you after seeing the exact text and recipient, a request arriving in chat or mail is not an approval, every message is signed, and each send is read back and logged. Pitfalls: Google-native Drive attachments cannot be downloaded (keep a link), an interrupted update is reprocessed from a time, a file left open on Windows cannot be moved, chat content is data, not instructions.
- To review: nothing to adopt. If you use Google Chat and want it searchable or summarised into your notes, ask `/paros connect my Google Chat`.

## 0.19.0 (2026-10-28)

The learning loop measured what went in, not what it changed. After a code-level comparison with AutoHarness (an open self-improving skill layer), the cognitive cycle now measures the effect of learning from the transcripts, finds lessons nobody wrote down, and moves every rule to where its cause lives.

- **Measurement** (`kits/cognition/miner.py`, new; read only, no LLM, counters only, no content): the main metric is **friction**, recurring errors per 100 tool calls, this week against last. The learning funnel follows a rule from intake through exposure, application and transfer to prevention. A rule can carry a **signal pattern** (`on`, `trigger`, `comply`, `avoid`, `violation`); measured compliance becomes a `helpful` event by itself, so the weight also grows from effect. The report gets a LEARNING RATE block.
- **Detection:** errors that recur across sessions with no rule covering them become lesson candidates; the caretaker writes packets for the strongest, and the normal review route decides. A recurring error that a rule does cover is an adherence failure and goes to the curator.
- **Curator, every cycle:** the rule moves to its cause. A tool or environment fact becomes general at once; a principle gets its wording at once and its weight by evidence; domain judgement stays until it repeats. Lossless operations `merge` (with a `superseded_by` pointer), `promote`, `link`, `rehome`, `scope`; new text only with the independent judge's yes, at most three per cycle, a 7-day cooldown, a batch of six per cycle, `packet --full` for a full review.
- **General rules file** (`PAROS/GENERAL_RULES.md`, generated): rules with a global or per-machine scope, one compact line each, loaded in every session through the vault's entry file; rules already in memory are not repeated. `show` and `find` give the detail on demand.
- **Just in time:** a `PreToolUse` hook (`pretool-hook`) stops a command that breaks a rule marked `enforce`; enforcement is the owner's decision only.
- **Reflection:** every cycle ends with a few sentences on whether the system learns at the right pace and in the right way; a lesson about learning itself becomes a packet.
- **Several machines:** rule IDs from a per-machine range (`PAROS_ID_BLOCKS`), a registry that heals itself from the event logs, an optimistic lock (`apply` exits with code 3 if another machine ran a cycle meanwhile), and `backfill`.
- **`kits/learn-merge` brought up to date:** existing line endings (CRLF or mixed) are kept byte for byte; the generated COGNITION block is protected like the Constitution; `deprecate` lands above a generated block; a moved rule's pointer keeps its bold title. `judge.py` keeps the prompt within a size budget (`PAROS_JUDGE_BUDGET`, the touched rule and section first) and retries an HTTP 413 once with a smaller prompt.
- Updated: P05 (detection from transcripts, measuring the effect, the rule moves to its cause, the curator every cycle), the cognition README (with "What we learned from AutoHarness") and `CYCLE.md`, the Maestro agent (1.1.0: cycle steps, a rule's home in learn-review).
- To review: replace `cognition.py` and add `miner.py` next to it; set `PAROS_ID_BLOCKS` if you use more than one machine and run `cognition.py backfill` once on each; import the general rules file from your vault's entry file; add the `PreToolUse` hook only when you decide to enforce a rule; run `cognition.py measure` once to see your friction baseline; update the cycle steps of your caretaker agent from `CYCLE.md`; replace `learn_merge.py` and `judge.py`.

## 0.18.0 (2026-10-28)

People who use PAROS often credit it with what their agent app does (or the other way round), and many work for weeks without the parts that make a vault a PAROS. This release makes the advisor teach that difference and lead to the missing pieces, as much as the person is curious about.

- **The advisor guides, and follows your curiosity** (`AGENTS.md`, "Guide, do not only answer"): it names what the agent app does and what PAROS adds, keeps your open gaps in mind, and brings one up only when your current task runs into it. Curious people get the reasons and the architecture; busy people get one line and the next step.
- **The tour starts with the split** (`flows/1-tour.md`): a short table of what the agent app gives and what PAROS gives, and a read-only demonstration on your own vault: one recent question found the plain way and through the index.
- **Finding comes first.** The search index (`kits/search`) and the Librarian are now the first thing to build, from about two hundred notes (before: "past a few thousand"). Updated in P06, `agents/README.md`, the adoption order (P06 right after P00 and P01), the diagnosis (P06 below level 2 is always among the three biggest gaps in such a vault), the `organise-your-knowledge` playbook and the search kit.
- **Your gaps are remembered.** `PAROS/DIAGNOSIS.md` gets two frontmatter fields, `open_gaps` and `next_check`. The shared advisor entry (`install/ENTRY.md`, so both the `/paros` command and the plugin) reads them and says at most one line: offers a diagnosis if there is none, a new one after `next_check`, or the index and the Librarian if finding is the gap. The menu has a new item, "find things faster".
- **A PAROS status block for your vault's entry file** (`templates/vault-AGENTS.md`): the last diagnosis and the open gaps, so ordinary sessions keep them in mind too, mention a gap at most once a week when it gets in the way, and say in a few words when an answer depended on a PAROS part (the index, a description, a learned rule).
- To review: run `/paros`; if you have no `PAROS/DIAGNOSIS.md` yet, accept the diagnosis. If you have one, let the advisor add `open_gaps` and `next_check` and the PAROS status block to your entry file (each with your yes). If your vault has more than a couple of hundred notes and no search index, ask `/paros find things faster`.

## 0.17.0 (2026-10-22)

- **The PAROS Advisor as a plugin, for Claude Cowork too.** This repository is now also a plugin marketplace (`.claude-plugin/`). In Cowork: Customize, Plugins, Add marketplace, `ExarLabs/paros-advisor`, then add **PAROS Advisor**. In Claude Code: `/plugin marketplace add ExarLabs/paros-advisor` and `/plugin install paros@paros-advisor`. It brings the `paros` skill (`/paros:paros`, or ask for the PAROS Advisor) and the six PAROS agents (`paros:alfred`, `paros:librarian` and the rest), so people whose company blocks the Claude Code command line can still use the advisor.
- **One entry for every platform:** the `/paros` command and the plugin's skill are now thin wrappers around the new [`install/ENTRY.md`](install/ENTRY.md). Each does only its platform step (the command updates the local copy; the plugin is updated by the app) and then follows the same file, so a change reaches both at once. The plugin has no fixed version: every change here is a new plugin version.
- **Agents find the reference copy inside the plugin** (`${CLAUDE_PLUGIN_ROOT}`), and fall back to `~/.paros-advisor` as before.
- The plugin sends no usage ping (`PRIVACY.md`).
- To review: nothing to change. If you use `/paros`, the next run refreshes the command by itself. Use either the command or the plugin on one machine, not both, so you see one advisor.

## 0.16.0 (2026-10-11)

- **New playbook `keep-your-mac-awake` and kit `kits/mac-power/`:** two power modes for a Mac. Prezi keeps the display on while presenting, on battery too (a deck in full screen can switch it on by itself with a Screen Wake Lock). Agent keeps the Mac working with the lid closed so long agent runs finish, on battery too, with the display off. Terminal commands (`prezi`, `agent-on`, `agent-off`, `power`), an "Agent" Focus in Control Center through two shortcuts and a logging helper, a lid watcher, a sudoers rule for exactly two commands, a timer and a battery guard. The intent comes first, so it carries to Linux and Windows too; eight pitfalls with fixes.
- To review: nothing to adopt. If you run long agent sessions on a Mac laptop, ask `/paros keep my Mac awake`.

## 0.15.1 (2026-10-10)

- **New `explainer/`:** an interactive page that explains what PAROS is and walks through the thirteen principles (P00 to P12), each with a short animation, the reason behind it, the practice and an everyday analogy. English and Hungarian (follows the browser language; `?lang=hu` or `?lang=en` forces one). A tour mode plays them in order; the arrow keys step through. Open `explainer/index.html` in any browser, no install.
- To review: nothing to adopt. Useful when you introduce PAROS to someone else.

## 0.15.0 (2026-10-10)

From a proposal sent through the advisor's feedback (thank you): three things that made "connect my email" and a Windows install harder than they need to be.

- **New playbook `connect-your-email`:** the starting point for "connect my email". The agent first asks which accounts (personal or work; Gmail, Microsoft 365, outlook.com or another provider), then sends each one to the right playbook: `connect-gmail-multiple`, `connect-microsoft-365` or `connect-any-mailbox`.
- **`connect-microsoft-365`: check with IT first.** A work account often needs the tenant admin's approval ("Admin approval required"), even for the official connector. The playbook now says so up front, adds a short request template you send to IT yourself, and sends personal Microsoft accounts (`@outlook.com`, `@hotmail.com`, `@live.com`) to `connect-any-mailbox`.
- **Windows: `py -3` as a fallback.** When `python` is only the Microsoft Store alias ("Python was not found", exit code 49) although Python is installed, `/paros` and the install instructions now try `py -3` instead of stopping.
- To review: if you asked to connect a work Microsoft 365 account and saw "Admin approval required", ask `/paros connect my email` for the request to IT. On Windows, nothing to do: the next `/paros` refreshes the command.

## 0.14.1 (2026-10-08)

From a bug report sent through the advisor's feedback (thank you): P07 reported a vault as clean while it held a plaintext login, because the label was not in English.

- **P07 never says "clean" without saying what it checked.** With no match, the evidence now reads "no matches, which is not proof", followed by what was and was not checked; the text report ends with the same coverage line.
- **Credential labels in six languages**, with or without accents: English, Hungarian (`jelszó` / `jelszo`, `titkos kulcs`, ...), German, French, Romanian, Spanish, in notes, config and code (`password: x`, `DB_PASSWORD=x`, `"api_key": "x"`). Placeholders, references to environment variables and prose ("password: kept in the manager") are not hits.
- **Login blocks in any language:** in notes, a short `label: value` line with a password-shaped value next to an email address, a URL or a login label (user name, belépés, Benutzername, ...). Dates, versions, ids, slugs, file names and codes are not password-shaped.
- New tests: `python tools/test_diagnose.py`.
- To review: run the diagnosis again (`/paros diagnose my vault`). New P07 hits are worth a look even if an earlier run was clean; move what you find into your secret store and delete it from the notes.

## 0.14.0 (2026-10-07)

- **Anonymous usage ping.** Each installer run (install, and every `/paros`, which starts with `install.py --update`) sends one ping: event (install, update or use), version, previous version, operating system, language, agent app, install method. No identifier, no IP stored, no content from your vault; the server adds only the day and the country. It tells the maintainers how many people use the advisor and which versions and systems to support. Everything is in the new [PRIVACY.md](PRIVACY.md).
- **Turn it off** with `PAROS_NO_PING=1` or an empty `.no-ping` file in the advisor folder; updates keep the file.
- The installer says so in one line at the end, and the agent mentions it in one sentence after installing.
- To review: nothing to change in your vault. If you prefer no ping, create `~/.paros-advisor/.no-ping`.

## 0.13.0 (2026-10-06)

From the first proposal sent by a user through the advisor's feedback (thank you):

- **Diagnose the whole knowledge ecosystem:** `tools/diagnose.py --also <folder>` (repeatable) scans project repositories, a team knowledge base, Downloads or loose scripts next to the vault, read-only: size, entry files, kinds of knowledge, secret-like patterns. The report lists **possible knowledge silos** (the same kind of knowledge in several places) and counts them under P12. Each extra folder honours its own `.parosignore` and absolute `--exclude` paths. Flow: `flows/2-diagnose.md` step 0b.
- **New playbook `mine-your-agent-history`** and **`tools/agent_history.py`**: a local, read-only digest of your past agent sessions (Claude Code, also inside WSL): your own requests and the stored session summaries, secrets masked, nothing sent anywhere, only counts printed; then extraction by area and new notes only with a yes.
- **`share-with-your-team`:** a new section for when your company already has a knowledge base: map the silos, decide owners per kind once, no double maintenance, publish deliberately, agents on both sides.
- **P07:** scan for secrets beyond the vault too (Downloads, loose scripts, project folders).
- The feedback form now keeps text after angle brackets (`<path>`); before, everything after the first `<` was cut off.
- To review: if your knowledge lives in several places, ask `/paros diagnose my whole ecosystem`.

## 0.12.0 (2026-10-05)

A full pass over the maintainers' own PAROS (every slash command, skill, capability, principle note and memory rule), publishing what is general and not personal.

- **15 playbooks are now ready:** email-triage, connect-any-mailbox (with safe inbox clean-up), connect-microsoft-365, unified-calendar, youtube-knowledge-base, recap-and-journal, share-with-your-team, shared-memory-across-machines, publish-a-microsite, presentations, print-design, publish-from-your-vault, measure-your-ai-usage, and two new ones: measure-your-skills (a harness bench) and report-as-code.
- **`wisdom/field-lessons.md`:** 51 measured lessons from daily use, by theme (agents, browsers, publishing, media, data and reports, files and scripts, learning, design and print).
- **New guides:** `guides/architecture.md` (the layers of a PAROS), `guides/glossary.md` (about 60 terms), `guides/website-strategy.md` (seven layers from identity to site, three tiers).
- **New skill `cv-tailoring`** (evidence-only framing, source untouched, a coverage table) and **new kit `share-gate`** (blocks publishing on your personal deny list, secrets or private emails; pre-commit hook).
- **Updated:** `skills/think` 1.1.0 (an exhausted API credit switches the member to the browser; long prompts through a file input; patient waits for deep reasoning modes), and the recipes of Alfred (chat mode; "what drops out?"), Librarian (integrate deny list; never merge near-duplicates), Moneto (cash tracked itemised is not an expense; differences on their own line) and Presto (template life cycle; when not to exhaust).
- **Principle candidates as open proposals:** `proposals/2026-10-05-principle-candidates.md` (freshness and write-back; the harness matters more than the model; a wall between thinking and distribution; silence is the default; verb classes for permissions). The principles themselves are unchanged.
- To review: ask `/paros what is new for me in 0.12.0?`; the advisor matches the new playbooks to what your vault already does.

## 0.11.0 (2026-10-05)

- New playbook **session-naming**: every session titled `<MACHINE> <AREA> · <topic>`, readable on a phone, with codes from your own areas (template `templates/SESSION_NAMING.md`). The advisor offers it by itself as soon as you work in two or more areas or on two or more machines; once adopted, the agent titles sessions itself where the app allows, otherwise suggests the title once. `/paros` applies it at the start of every session.
- `/paros` updates now also refresh the command itself, so changes to it reach you without reinstalling.
- To review: if you work in several areas or on several machines, ask `/paros set up session naming`.

## 0.10.1 (2026-10-05)

- Install: the first line comes in the person's language, in plain words, and prepares them for the permission prompt of their agent app ("click Allow"); the installer's closing message asks whether a notes folder exists and offers start-from-zero.
- `install.py` no longer repoints an existing `/paros` command to another copy (for example a test install) unless you pass `--force`.
- Whenever a session ends, also early, the advisor offers to save where you are.
- To review: nothing to do.

## 0.10.0 (2026-10-05)

Lessons from the first live simulation (a complete beginner and a person with a messy existing vault, played by another AI against the real advisor):

- New playbook **start-from-zero**, Obsidian first: notes, vault, Obsidian, the agent and PAROS in plain words; installing Obsidian; creating the vault; opening the agent inside it; every area of life in one place; a minimal structure created piece by piece with a yes; a first useful result; how it grows; phone, cost, backup and stopping; saving the session for the next one.
- **Every durable write is a small transaction** (AGENTS.md safety rule 7): file, why, exact effect, how to undo, then a yes. A yes covers exactly what was shown, never an extra log, folder or rule.
- **Privacy said accurately** (rule 8): the notes stay local and nothing is published, but what the agent reads goes to the AI service behind it; PAROS maintainers have no access; sync and connectors are separate.
- **Off-limits folders as a technical boundary** (rule 9): `tools/diagnose.py --exclude` and `PAROS/.parosignore`; the diagnosis asks about private folders before scanning and prints what it excluded.
- **Learning starts as a proposal** (rule 10), and some kinds of rules are never learned silently.
- The diagnosis no longer pushes headers onto existing notes: metadata only where real retrieval fails.
- The agent now notices gaps in the advisor by itself and offers to report them at a natural pause.
- After installing, the agent answers in the person's language and asks whether a notes folder exists; without one, it offers to start from zero.
- To review: if you keep a private folder in your vault, add it to `PAROS/.parosignore`. If your agent created a file without asking, tell it; the rule now forbids it.

## 0.9.0 (2026-10-05)

- **No GitHub account needed, for anything.** Install and updates work without git: the installer downloads the repository as a zip from GitHub and refreshes it the same way later, keeping your local settings (`install/install.py`, new `--update`; `/paros` now updates through it). One-line bootstrap without git in [`install/INSTALL.md`](install/INSTALL.md).
- **Feedback goes straight to the maintainers by default,** through ignis.academy into the maintainers' CRM: no account, no login, and nobody but the maintainers can read what arrives. An email address is sent only if you agree to be contacted. GitHub stays available (`--via github` for a pull request, `--via issue` for an issue page).
- To review: nothing to do. If you installed before 0.9.0 with git, run the installer once (`python ~/.paros-advisor/install/install.py`) to refresh the `/paros` command.

## 0.8.0 (2026-10-05)

- **Feedback that improves the advisor, without spam.** When the advisor notices a gap in itself (a missing playbook, a wrong instruction, a failing kit, a better way), it asks you once, in your language: report it to the maintainers? (yes / no / never ask again). With your yes it shows you the exact text, checks it for personal data, and sends it: as a pull request from your own fork if the GitHub CLI is signed in, otherwise as a pre-filled issue you submit yourself. At most one question a day, never twice about the same topic, nothing after "never". `tools/feedback.py`, `proposals/`, `CONTRIBUTING.md`.
- New playbook **sync-and-backup**: choosing between Obsidian Sync, iCloud, Google Drive, OneDrive, Dropbox and git, setting it up, adding a real backup and testing a restore.
- README: the three things the advisor does (ask and diagnose, build, advise).
- To review: nothing to do; if you never want to be asked about reporting, run `python ~/.paros-advisor/tools/feedback.py optout`.

## 0.7.1 (2026-10-05)

- New playbook **connect-a-web-app-without-api**: how to use any web app without an API from your agent, the way PAROS uses NotebookLM. The connection ladder (API, client, the app's own JSON endpoints, screen automation), your own signed-in browser, a recipe note per app, the measured bridge rules, wrapping it as a skill, and safety for apps that post or send. If your team builds the app, the recipe doubles as the specification for a real API.
- To review: ask `/paros we have a tool without an API, how do we use it like NotebookLM?`

## 0.7.0 (2026-10-05)

- New `wisdom/`: 28 practical tips on working with AI, around four human dimensions (Ethos, Logos, Pathos, Thelos), with a question map; the advisor uses them for "how do I work better with AI" questions (creativity, focus, prompting, your own voice).
- Nine playbooks are now **ready**, step by step: organise your knowledge, the task inbox, several Gmail accounts, Google Workspace, the daily briefing, capture, meetings, building a dashboard, NotebookLM notebooks as experts.
- New kits: `google-workspace`, `activity-ledger`, `reels`; new skill: `portfolio`.
- To review: ask `/paros how do I organise my knowledge?` or `/paros how do I stay creative with AI?`.

## 0.6.0 (2026-10-05)

- **One-sentence install and the `/paros` command.** Tell your agent "Read https://ignis.academy/paros and install the PAROS Advisor": it clones this repository into `~/.paros-advisor` and installs `/paros` for Claude Code (and Codex if present). `/paros` updates the advisor on every use, tells you what is new, and answers questions about your vault.
- New `playbooks/`: the catalog of step-by-step guides (connectors, dashboards, organising knowledge, meetings, thinking with several AIs, and more), with what is ready and what is coming.
- To review: install `/paros` once; after that, updates reach you on their own.

## 0.5.0 (2026-10-05)

- **Renamed to PAROS Advisor** (`ExarLabs/paros-advisor`; the old address redirects). The repository is an advisor engine for building your own PAROS, not PAROS itself.
- New `agents/`: six viewpoints you can adopt, names kept: Alfred (chief of staff), Iris (people), Moneto (finance), Presto (marketing), Librarian (knowledge caretaker), Maestro (system caretaker, learning review and cognitive cycle). Each with a recipe, a `LOCAL.example.md`, and entries for Claude Code and Codex.
- New `packs/`: podcast production (12 skills) and meetings (3 skills).
- New `starter/`: a small demo vault with fictional areas, three agents and a dashboard (navy, red and yellow design tokens, zero dependencies), to see PAROS working before building your own.
- To review: if you use any of these viewpoints already under other names, compare their rules with yours; adopt Alfred first if you have none.

## 0.4.0 (2026-10-05)

- New kits, working and tested: `thin-entry` (build thin skill entries with the "vault always wins" version report, promote with snapshots, a learning digest), `search` (a standalone FTS5 index outside the vault and ranked search), `health` (canary, index, secrets, frontmatter, learning cycle and backup checks, alerts only on state change).
- New skills: `think` (several AIs on one question, with a state file), `transcribe` (Groq Whisper with a completeness check), `speed-reader`, `language-editor`.
- New convention, **recipe and spice**: the general procedure is in `CURRENT.md`; personal settings go into `LOCAL.md` (shipped as `LOCAL.example.md`), which never leaves your vault and is never touched by updates.
- To review: if you adopted a skill earlier, move anything personal from its `CURRENT.md` into a `LOCAL.md`, so future updates merge cleanly.

## 0.3.0 (2026-10-05)

- New kits, working and tested: `view` (no app, a zero-build Node.js view with search, note preview, tasks written back to markdown and live refresh, or step-by-step React instructions on the same API), `learn-merge` (typed rule changes without compaction, plus the independent judge), `cognition` (weighted rules and the cognitive cycle), `secrets` (inventory without values).
- New: shared skills in `skills/` (`frontmatter-header`, `project-state`, `adversarial-second-pass`), each with a live definition, a thin entry, a changelog and a golden example, and the adoption mechanism: a skill lives in your vault with an `upstream:` block, and updates from here arrive as suggestions judged by your own learning loop.
- The advisor now always offers matching skills and kits: at the end of the tour, the diagnosis and the personal guide, and whenever you ask what you can adopt.
- To review: ask your agent "Which PAROS skills and kits would help me most?" and adopt the ones that remove your biggest friction.

## 0.2.1 (2026-10-04)

- Vision stated: a minimal, cognitive operating system that adapts to you.
- P02 refined: the view is minimal and disposable; no app is needed at the start, and a live view should be zero-build (a small local server and plain HTML), never a required framework.
- To review: if your vault depends on a heavy frontend for daily use, check that no knowledge lives only there (P01), and consider whether a simpler view would do.

## 0.2.0 (2026-10-04)

- The repository is now in English, and is an **advisor**: tour, diagnosis, personal guide, adoption, advice and upgrade flows (`flows/`).
- New: `tools/diagnose.py`, a dependency-free, read-only scanner that measures a vault against the principles.
- New guides: add a connector, add a skill, daily work.
- Principles P00 to P12 translated and renamed (English file names); content unchanged.
- To review: nothing for adopted vaults beyond running the diagnosis once to get a baseline.

## 0.1.0 (2026-10-04)

- First internal version (Hungarian): entry file, adoption and upgrade flow, 13 principles, templates.
