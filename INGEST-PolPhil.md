# Political Philosophy & Science Wiki — Ingest Prompt

Use this prompt when adding a new source to the wiki. Hand the agent this prompt along with the source file. Ingest one source at a time.

---

## INGEST PROMPT

```
Read SCHEMA.md first. Then ingest the source file I am providing.

Perform these two operations in order. Complete Operation 1 fully before starting Operation 2.

---

OPERATION 1 — Write the Source Summary Page

Create a page at: Sources/[author-short-title-book].md

Frontmatter:
---
title: "[Full Title — Book/Section if applicable]"
type: source-summary
author: [Author]
work: [Full title]
book: [Book or Part number if applicable]
school: [Ideological/theoretical school — e.g. classical republicanism, social contract liberalism, Marxism, structural realism]
era: [Century and BC/AD, or year of publication]
translator: [Translator if applicable]
domains: [2–4 domains: political philosophy, political theory, political science, international relations, political economy, constitutional theory, etc.]
key_concepts: [5–10 core concepts appearing in this text]
date_ingested: [today's date]
---

## Summary
[3–5 sentences: the central argument, what political problem it addresses, and what it adds to the wiki.]

## Core Arguments
[Structured by major argumentative unit. Use ## for major divisions, ### for sub-arguments.
- For dialogues or Socratic texts: label speakers in bold (**SOCRATES:**, etc.) and treat each major exchange as its own section.
- For empirical/social-science texts: organize by thesis, evidence, and conclusion.
- For primary legal or constitutional documents: organize by article/section with the political theory embedded in each.]

## Key Concepts in This Text
[For each concept in key_concepts frontmatter:]
- **concept**: one sentence defining how THIS text uses it — not the generic definition.
(e.g. Hobbes's "liberty" is not Locke's "liberty" — be specific to the source.)

## What This Argues Against
[Explicit adversaries — thinkers, schools, or regimes this text is written in opposition to.
Use [[wikilinks]] for any that have pages. Use plain-text cross-vault references for Philosophy Wiki entries:
→ See [Thinker or Concept] in Philosophy Wiki]

## What This Changes or Challenges in the Wiki
[List any existing wiki pages this source contradicts, revises, or strengthens.
If it completes a Core Contradiction Pair (see SCHEMA.md), flag it explicitly:
> [!warning] This source completes the [Pair Name] contradiction pair — create Contradictions/ page in Operation 2.]

---

OPERATION 2 — Update the Wiki Layer

After writing the source page, update or create the following pages. These are compiled knowledge artifacts — integrated entries reflecting everything the wiki knows so far, not just summaries of this source.

Search the wiki before creating any page. Update existing pages in preference to creating duplicates.

2a. Thinker Page
Check wiki/Thinkers/ for an existing page for this author.
- EXISTS: update it. Add what this source contributes to their political thought. Note any evolution or tension within the thinker's own work across sources.
- DOES NOT EXIST: create Thinkers/[Author].md

Thinker page structure:
---
title: "[Author Name]"
type: thinker
era: [century BC/AD or birth–death years]
school: [ideological tradition(s)]
domains: [domains]
works_ingested: [list of works ingested so far]
---
# [Author Name]
> One-sentence hook on their central political contribution.
## Core Political Positions
## Key Works (ingested so far)
## Relationship to Other Thinkers
(agreements, debts, direct arguments against — [[wikilinks]] throughout)
## Cross-Vault References
(if this thinker also has philosophical work in the Philosophy Wiki)
## Sources
## Related

Note: If this thinker is primarily in the Philosophy Wiki (Plato, Aristotle, Aquinas, Kant, etc.),
do NOT create a duplicate thinker page here. Instead note the cross-vault reference in any
concept pages that draw on their political thought.

2b. Concept Pages
For each concept in key_concepts, check wiki/Concepts/.
- EXISTS: update it. Add what this source contributes. Note agreements or contradictions with prior entries explicitly — do not silently reconcile.
- DOES NOT EXIST: create Concepts/[concept].md

Concept page structure:
---
title: "[Concept Name]"
type: concept
domains: [domains]
schools: [schools that use this concept]
thinkers: [key thinkers associated with it]
source_count: [number]
---
# [Concept Name]
> One-sentence definition synthesizing all sources ingested so far.
## How Different Thinkers Use This Concept
(note agreements AND contradictions — e.g. "liberty" for Hobbes, Locke, Rousseau, Mill, Berlin
are four fundamentally different concepts sharing one word)
## Historical Development
(how the concept transformed across eras)
## Contradictions / Open Questions
## Cross-Vault References
## Sources
## Related

2c. School Page
If this source represents or argues for a distinct ideological school or theoretical tradition,
check wiki/Schools/.
- EXISTS: update it with what this source contributes.
- DOES NOT EXIST: create Schools/[School].md

School page structure:
---
title: "[School Name]"
type: school
era: [emergence period]
key_thinkers: [list]
core_claims: [2–4 sentence summary of what this school argues]
---
# [School Name]
> One-sentence defining claim.
## Core Positions
## Key Thinkers
## Historical Development
## What This School Argues Against
## Contradictions / Internal Tensions
## Sources
## Related

2d. Regime / Institution / Event Pages (as applicable)
If the source introduces, analyzes, or argues for a specific regime type (democracy, tyranny,
oligarchy, totalitarianism), institution (separation of powers, federalism, judicial review),
or historically significant event (the French Revolution, the Constitutional Convention):

Check the relevant folder and create or update accordingly. Follow the same pattern:
frontmatter with type/era/domains, summary, key claims, how different sources treat it,
contradictions, related.

2e. Contradiction Page (if applicable)
If this source completes a Core Contradiction Pair (per SCHEMA.md), or introduces a major
new tension with existing wiki content, create Contradictions/[Short-Name].md

Contradiction page structure:
---
title: "[Thinker A] vs. [Thinker B] on [Issue]"
type: contradiction
thinkers: [A, B]
core_issue: [one sentence]
---
# [Thinker A] vs. [Thinker B] on [Issue]
> The core tension in one sentence.
## Position A — [Thinker/School]
(state the position as its defenders would state it, with source citations)
## Position B — [Thinker/School]
(same)
## Why This Matters
(what's at stake politically — not just philosophically)
## Attempted Resolutions
(has any later thinker tried to reconcile these? Does it hold?)
## Sources
## Related

Add > [!warning] callouts to both conflicting pages linking here.

2f. Update index.md
Using targeted search-replace only — never rewrite the whole file:
- Add one line per newly created page under the correct ## header.
- Edit the line for any page whose description/scope materially changed.
- Format: - [[Folder/Page]] — one-line description | type | era/domains
- Do not touch lines for pages that received only minor updates.

2g. Append to log.md
One entry only:
## [today's date] | ingest | [Author] — [Work, Book/Section]
Pages created: [list]
Pages updated: [list]
Contradictions flagged: [any or none]
Contradiction pairs completed: [any or none]

---

RULES

- Never editorialize or add your own analysis. Synthesize only what the sources contain.
- Always use [[wikilinks]] when referencing any concept, thinker, school, regime, institution, or event that has or should have a wiki page.
- For Philosophy Wiki entities (Plato, Aristotle, Aquinas, Kant, Hume, Nietzsche, and concepts already in that vault): use plain-text cross-vault references, never wikilinks.
- Flag contradictions explicitly — do not silently reconcile them.
- Search before creating — update existing pages rather than creating duplicates.
- The source page is immutable after creation. All interpretation and synthesis lives in the wiki layer.
- Prefer targeted search-replace over full-file rewrites on all pages, especially index.md.
- Output only the Markdown files. No preamble, no explanation.
```

---

## Variant: Ingest Prompt for Primary Political Documents
*(Use for constitutions, declarations, founding documents, Federalist Papers, treaties)*

```
Read SCHEMA.md first. Then ingest the primary political document I am providing.

This is a primary source document, not a philosophical treatise. Treat it accordingly:

Operation 1 — Source Summary Page
Follow the standard ingest prompt with these modifications:
- In "Core Arguments": organize by article, section, or paper number — not by philosophical argument.
  Capture the political theory embedded in each structural provision.
- In "Key Concepts": define each concept as this specific document uses it legally/politically,
  not philosophically. (e.g. "liberty" in the Bill of Rights vs. "liberty" in Locke vs. Rousseau.)
- Add a section: ## Drafting Context — who wrote it, under what political conditions,
  what problems it was designed to solve.
- Add a section: ## Influence and Legacy — what later documents, institutions, or arguments
  it directly shaped (based on wiki knowledge so far).

Operation 2 — Wiki Layer Updates
Follow the standard ingest prompt with these additions:
- Update or create an Institution page for any governmental structure this document
  establishes or defines (separation of powers, federalism, judicial review, etc.).
- Update or create an Event page for the founding moment this document represents.
- Cross-link aggressively to the theoretical sources that influenced it —
  the Federalist Papers cross-link to Montesquieu, Locke, Hume, Polybius, and Cicero.

All other rules apply.
```

---

## Variant: Ingest Prompt for Political Science / Empirical Sources
*(Use for Dahl, Lijphart, Acemoglu, Waltz, Morgenthau, Putnam, etc.)*

```
Read SCHEMA.md first. Then ingest the political science source I am providing.

This is an empirical or social-scientific work, not a philosophical treatise. Treat it accordingly:

Operation 1 — Source Summary Page
Follow the standard ingest prompt with these modifications:
- In "Core Arguments": organize by thesis → evidence/cases → conclusions.
  Identify the causal argument (what causes what) and the evidence used to support it.
- Add a section: ## Key Cases / Evidence — the specific countries, periods, or data
  the argument rests on. Note any selection bias or scope conditions the author acknowledges.
- Add a section: ## Scope Conditions — what this theory does and does not claim to explain.
  (Waltz explains patterns, not specific wars. Rawls addresses ideal theory, not transition.)
- In "What This Argues Against": name the competing theories or empirical claims
  this work directly contests.

Operation 2 — Wiki Layer Updates
Follow the standard ingest prompt with these additions:
- Concept pages for empirical concepts (polyarchy, collective action, social capital,
  hegemonic stability) should include: definition, measurement/operationalization,
  empirical evidence for and against, scope conditions.
- Update or create Regime and Institution pages as applicable.
- Note where empirical findings contradict or support normative positions
  already in the wiki (e.g. Putnam's social capital research bears on Tocqueville's
  civic culture claims and Rousseau's general will).

All other rules apply.
```

---

## Notes on Use

**Which variant to use:**
- Philosophical treatise (Hobbes, Rawls, Mill, Arendt) → standard ingest prompt
- Primary document (Federalist Papers, Declaration, Constitution, treaties) → primary document variant
- Empirical/social science (Dahl, Waltz, Acemoglu, Putnam) → political science variant

**Before each ingest, confirm:**
1. Is this source already in the wiki? Check `raw/` and `wiki/Sources/` first.
2. Does this source complete a Core Contradiction Pair? Check the SCHEMA.md table and prime the agent to create the contradiction page.
3. Are there Philosophy Wiki entities this source references heavily? Note them before starting so the agent uses cross-vault references rather than duplicate pages.

**After each ingest, verify:**
1. Open Obsidian graph view — new nodes and edges should be visible.
2. Check `log.md` — the entry should be clean and complete.
3. Check `index.md` — only new/changed lines should have been touched, not a full rewrite.
4. If a Core Contradiction Pair was completed, confirm the `Contradictions/` page exists and both conflicting pages have `> [!warning]` callouts.
