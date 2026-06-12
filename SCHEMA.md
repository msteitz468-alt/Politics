# SCHEMA.md — Political Philosophy & Science Wiki

Configuration for the Political Philosophy & Science LLM Wiki. The agent (Claude, Grok, or other) **reads this file first** every session that touches the wiki, then follows it exactly.

> Keep one-line `CLAUDE.md` and `GROK.md` stubs at the vault root pointing here. This file is the single source of truth.

---

## The Idea

The agent maintains a persistent, interlinked markdown wiki that sits between you and raw sources. When you add a source, the agent reads it and **integrates** it — updating pages, adding cross-references, flagging contradictions — rather than just indexing for later retrieval. Knowledge compounds with every ingest. You curate sources and ask questions; the agent does all writing and bookkeeping. Obsidian is the IDE, the agent is the programmer, the wiki is the codebase.

---

## Architecture

1. **`raw/`** — immutable source documents. Agent reads, never edits.
2. **`wiki/`** — all agent-generated pages. Agent owns this entirely.
3. **`SCHEMA.md`** — this file. The rules.

---

## Structure

```
PolPhilVault/
├── SCHEMA.md
├── CLAUDE.md / GROK.md        # one-line stubs → "Read SCHEMA.md first"
├── raw/                       # immutable sources (+ raw/assets/)
└── wiki/
    ├── index.md               # lean catalog — see Index Rules
    ├── log.md                 # append-only change history
    ├── Sources/               # one source-summary per ingested source
    ├── Thinkers/              # philosophers, theorists, statesmen
    ├── Concepts/              # justice, sovereignty, liberty, legitimacy...
    ├── Schools/               # liberalism, conservatism, Marxism, realism...
    ├── Arguments/             # recurring lines of reasoning
    ├── Regimes/               # democracy, oligarchy, totalitarianism...
    ├── Institutions/          # separation of powers, federalism, courts...
    ├── Events/                # revolutions, founding moments, crises
    └── Contradictions/        # major unresolved tensions
```

Use `[[wikilinks]]` for all cross-references. Add subfolders as legs require (e.g. `Cases/` in Leg 7–8, `Treaties/` in IR leg).

---

## Cross-Vault References

This vault connects to a separate Philosophy Wiki (GrokVault). Thinkers and concepts already ingested there (Aristotle, Plato, Aquinas, Hume, Kant, Nietzsche) should **not** be duplicated here. Reference them as plain-text citations:

`→ See [Aristotle — Politics] in Philosophy Wiki`

Use this consistently so the agent never creates duplicate thinker pages for figures already living in the other vault.

---

## Current Domain Focus

```
Active leg:    Leg 3 — Early Modern (Social Contract)
Next leg:      Leg 4 — American/French Revolutionary
Full plan:     Ancient → Medieval/Renaissance → Early Modern (Social Contract)
               → American/French Revolutionary → 19th-Century Ideologies
               → 20th-Century Theory → Political Science (Empirical)
               → Contemporary & Applied
Schema last tuned for domain: Early Modern (Social Contract) (2026-06-05)
```

Before starting a new leg: update this block, review the Page Types table, run a lint pass.

---

## Page Types

Set `type:` in frontmatter. Add new types to this table as legs require.

| type | for | folder |
|---|---|---|
| `source-summary` | one per raw source | `Sources/` |
| `thinker` | a philosopher, theorist, statesman | `Thinkers/` |
| `concept` | a single idea/term | `Concepts/` |
| `school` | an ideological tradition or movement | `Schools/` |
| `argument` | a recurring line of reasoning | `Arguments/` |
| `regime` | a form of government | `Regimes/` |
| `institution` | a structural political arrangement | `Institutions/` |
| `event` | a historically significant political moment | `Events/` |
| `contradiction` | a major unresolved tension | `Contradictions/` |
| `analysis` | a filed answer to a query | `wiki/` |
| `note` / `overview` | scratch, landing pages | `wiki/` |

*Upcoming legs will add:* `case` (Leg 7, comparative politics), `treaty` (IR leg), `policy` (Leg 8).

---

## Page Anatomy

```markdown
---
title: "Page Title"
type: concept
era: "4th century BC"
schools: [republicanism, liberalism]
domains: [political philosophy, ethics]
thinkers: [Aristotle, Rawls]
created: "2026-06-05"
updated: "2026-06-05"
source_count: 1
sources: ["raw-filename.md"]
tags: [political-philosophy]
---

# Page Title
> One-sentence hook.

## Summary
(Synthesis reflecting ALL sources so far — not just the latest.)

## Key Claims / Positions
(For concept pages: "How Different Thinkers Use This" with explicit agreements/disagreements noted.)

## Historical Development
(How this concept/institution/regime type evolved across eras — especially important for
concepts like sovereignty, justice, liberty that transform radically over time.)

## Contradictions / Open Questions
- > [!warning] Conflicts with [[Other Page]] on X — see [[Contradictions/...]]

## Cross-Vault References
- → See [related concept] in Philosophy Wiki (if applicable)

## Sources
- [[Sources/source-page]]

## Related
- [[Linked Concept]]
- [[Linked Thinker]]
```

Never invent data — leave a field blank if the info isn't in the source.

---

## Core Contradiction Pairs

These are the highest-value pages in the vault. Create a dedicated `Contradictions/` page immediately when the second text in each pair is ingested:

| Pair | Core tension | Create page when |
|---|---|---|
| Hobbes vs. Locke | Absolute vs. limited sovereignty; pessimistic vs. optimistic state of nature | After Locke ingest |
| Plato vs. Aristotle | Ideal vs. actual constitutions; philosopher-kings vs. the middle-class polis | After Aristotle ingest |
| Rousseau vs. Burke | General will / abstract reason vs. tradition / prescription | After Burke ingest |
| Rawls vs. Nozick | Distributive justice vs. self-ownership / minimal state | After Nozick ingest |
| Realism vs. Liberal Institutionalism | Anarchy and power vs. institutions and interdependence | After Keohane ingest |
| Marx vs. Mill | Collective emancipation vs. individual liberty | After Mill ingest |
| Arendt vs. Schmitt | Political action and plurality vs. decisionism and the exception | After Schmitt ingest (optional) |

Flag these explicitly in `index.md` as hub contradiction pages. They will be the most-linked pages in the vault.

---

## Operations

### Ingest (one source at a time)

1. Read the new file in `raw/` fully.
2. Write a **source-summary** page in `Sources/`.
3. Create or update the relevant **thinker / concept / school / argument / regime / institution / event** pages. Search the wiki first — update existing pages before creating new ones. Note what this source adds and any agreements or contradictions with prior entries.
4. Check the **Core Contradiction Pairs** table. If this source completes a pair, create the `Contradictions/` page now.
5. Add `[[wikilinks]]` to every entity that has or should have a page. Use plain-text cross-vault references for Philosophy Wiki entities.
6. **Index** — see Index Rules.
7. **Log** — append one entry to `log.md`.

Ingest one source at a time. Each source must see everything already in the wiki before the next arrives.

### Index Rules (PERFORMANCE-CRITICAL)

- **Never rewrite the whole index.** Use targeted search-replace to add or edit only the line(s) for pages created or substantially changed this ingest.
- Format: `- [[Folder/Page]] — one-line description | type | era/domains`
- Group under `##` headers by folder. Minor edits to existing pages (new cross-link, small addition) do **not** require an index change.
- Index only changes when a page is **created** or its scope materially changes.
- If index exceeds a few hundred lines, split by folder (`index-Concepts.md`, `index-Thinkers.md`).

### Log Rules

Append-only. One entry per operation:

```
## [2026-06-05] ingest | Source Title — created: X,Y / updated: Z / contradictions: none
## [2026-06-05] query  | <question> — filed [[Analysis - ...]]
## [2026-06-05] lint   | <findings and actions>
```

Never rewrite past log entries.

### Query

Read `index.md` first, then `grep` (scoped to `wiki/`) and read relevant pages. Synthesize with `[[wikilinks]]`. File substantial answers as `type: analysis`, add one index line, log it.

### Contradictions

- **Minor:** `> [!warning]` callout on both conflicting pages, each linking the other.
- **Major / recurring:** dedicated `Contradictions/` page stating each position, naming the pages and sources holding it. Link from both sides and from `index.md`. These are the highest-value pages in the vault — flag, never silently reconcile.

### Lint (at every leg transition, and periodically)

Check for: unflagged contradictions (especially the Core Contradiction Pairs), stale claims, orphan pages, concepts mentioned but lacking a page, missing cross-references, cross-vault references that should be plain-text but are wikilinks, index/frontmatter drift. Fix, then log as `lint`.

---

## Tool & Edit Discipline

- Prefer **targeted search-replace over full-file rewrites** — especially `index.md`. Full rewrites of large files cause stalls.
- Read a file before editing it.
- After changing wiki content: update the index (per Index Rules) and append to the log — minimum edits only.
- When moving a page: fix all inbound `[[wikilinks]]` and verify with `grep`.
- Vault path: `/home/mark/mnt/gdrive/AI/Obsidian/Politics`

---

## Tips

Obsidian Web Clipper → save articles directly to `raw/`. Graph view reveals ideological clusters and orphans — expect dense clusters around liberalism, Marxism, and realism. `git init` the vault for rollback. Dataview queries on `school`, `era`, and `domains` frontmatter fields enable powerful dynamic tables (e.g. all thinkers by school, all concepts by era).

---

*Created 2026-06-05 for Political Philosophy & Science Wiki. Tuned for Leg 1: Ancient & Classical.*
