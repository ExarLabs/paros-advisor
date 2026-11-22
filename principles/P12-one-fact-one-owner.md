# P12. One fact, one owner

**Principle.** Every fact has exactly one authoritative place. Every other occurrence is a reference, or an explicitly derived copy (with its source and date).

**Why.** If the same fact lives in two places, they drift apart sooner or later, and nobody knows which is true. An AI system will confidently quote both.

**Practice.**
- A **source map** (for example `ARCHITECTURE_BOUNDARIES.md`) says, per kind of data, what is authoritative and what is derived.
- The list of agents and their versions lives in one place; other documents link to it.
- In an external system's own domain (CRM, shared document store), the external system is authoritative (P08).
- A generated view (index, summary, HTML) always says what it was made from and when, and is never edited by hand.
- **One job, one system: build on what exists.** Before you build a new store, record type, field, table or tool, take stock of what is already installed and in use (how many records, who created them, what for), including what a colleague built. Extend or change that, with the colleague's agreement; a parallel solution needs a written reason and the owner's yes. In one case two custom record types were built for cost allocation before it turned out that the same events already lived in the installed ERP as projects, with invoices and payments.
- **The person's own words own the request.** When a long session is compacted, the summary is a derived copy of the conversation, and it rephrases what was asked. Re-anchor on the source: after compaction, give the agent the person's messages verbatim (the first one always, then the latest ones, within a size limit) and the end of its last answer. A small session-start hook on the compaction event can do this, read only and silent on error.
- **Before you survey or build in a shared repository, fetch.** Another machine or session may already have done the work: in one case a survey ran on a local copy fifteen commits behind, and about an hour of work was redone that already existed upstream. Fetch, look at the remote history of the target folder, and bring only the real difference.

**Check.**
- Pick a fact that changes often (for example an agent's version): in how many places does it appear, and do they agree?
- Pick the last thing an agent built: did it first record what already existed for the same job?

**Adopt.** A source map in the vault, and a rule in the entry file: "a new kind of data goes on the map before it is written".
