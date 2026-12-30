---
license: MIT
name: academic-paper-writing
description: Draft, structure, and revise academic papers or individual sections from research notes, evidence, or existing prose. Use for argument structure, definitions, formal methods, evaluation, figures and tables, citations, comments, and revision records across formats.
---

# Academic Paper Writing

Match the author's intended contribution, audience, language, and venue. Use the structure appropriate to the discipline and the requested deliverable. When authoring in Typst, pair this skill with `$typst-paper-writing` for Typst-specific layout, syntax, and build conventions.

## First read in a manuscript project

When you first read this skill for a manuscript project, read the project instructions and add or update a short entry in the applicable `AGENTS.md`. Direct future manuscript work to `$academic-paper-writing` and summarize the core rules on definitions, evidence, challenge framing, outline maintenance, and review notes. If the project is explicitly read-only, include the proposed entry in the handoff.

## Select guidance by task

Read the relevant references before working on that part of the manuscript. Combine them when a change crosses topics. Resolve links from this skill.

| Task | Guidance |
| --- | --- |
| Motivation, challenges, outlines, prose, terminology or dependencies | [Argument and story](references/argument-and-story.md) |
| Overview, design choices, algorithms, formalization, guarantees or conflicting accounts | [Method and formalization](references/method-and-formalization.md) |
| Research questions, experiments, metrics or results | [Evaluation](references/evaluation.md) |
| Diagrams, evidence displays or captions | [Figures and tables](references/figures-and-tables.md) |
| Source support, bibliography or citation registry | [Citations](references/citations.md) |
| Cuts, comments, incremental revisions or working records | [Revision and records](references/revision-and-records.md) |

## Core scientific requirements

1. **Identify the contribution and frame the challenges.** Establish the research question, the gap that motivates it, the contribution, and the available evidence. For a new method, pinpoint what it does differently from the closest prior approach and work backward to a question readers can understand without knowing the solution. Separate problem challenges (obstacles under any approach) from method challenges (difficulties created by specific design choices). Make the case-to-challenge mapping explicit in motivating cases and diagrams (e.g., “Case A illustrates Challenge 1”).
2. **Introduce concepts early and use every definition.** Define every technical or paper-specific concept in familiar language before any statement that relies on it, including inside other definitions. Trace definitions in both directions across reading order: use-to-definition and definition-to-use. Give the abstract, headings, figures, tables, and independently read supplements enough local context. Define metrics with population/denominator, units, and aggregation where relevant, and keep symbols consistent within scope.
3. **Choose the soundest design and stay within evidence.** Compare the proposed method, implementation, and manuscript wherever they differ. Prefer theoretical soundness, then clarity of presentation; never derive the specification by mechanically copying the code. Record discrepancies and their consequences for proofs and experiments. Keep proposed behavior, proven guarantees, implemented capabilities, and measured results distinct. Never invent findings, methods, or bibliographic details.
4. **Guide the reader in reading order.** Give every paragraph one readily identifiable topic sentence, usually at the start. Connect adjacent subsections through the question left open or the result the next part needs. Keep a current manuscript outline outside the published paper and sync it in the same revision whenever structure, section content, or claims change. In Methods, put all examples at the end of their respective subsections, after all subsubsections.
5. **Choose prose, notation, and displays cleanly.** Use adjectives sparingly and explain their basis. Prefer prose for simple conditions and formulas when readers need to inspect dependencies or calculations; explain what each formula means. Keep recurring notation short and unambiguous. Set table notes in smaller, legible text directly below the table, outside the caption. Present comparable experiments in a consistent order and account for any extra resources the method requires beyond baselines.

## Preserve the author's decisions and comments

- The draft establishes what to include. Its omissions imply no prohibitions. Keep the author's own account wherever it already expresses the point. Obtain agreement before adding substantive material or dropping, weakening, or replacing an author position. Raise concerns separately. A direct instruction counts as agreement for that specific change.
- Handle manuscript comments by type (see [revision and records](references/revision-and-records.md#review-comments-and-incremental-revision)):
  - **Unresolved review notes.** Leave untouched as open discussion items until their resolution is agreed.
  - **Typo-only review notes.** Delete directly once the typo is fixed.
  - **Other resolved review notes.** Never delete outright or leave raw discussion unchanged in full. Rewrite in place into clear requirements stating what to write and, where applicable, what not to write (only agreed requirements; no invented ideas or unagreed prohibitions).
  - **Other user comments.** Leave untouched; never edit or delete. Do not delete pre-existing user commented-out blocks unprompted; flag them for discussion instead.
  - **Stale comments.** If edits make a user comment or a previously confirmed summary comment outdated, mark it `stale` without deleting or rewriting the original note.
  - **Pending edits.** When a change requires a deferred follow-up edit elsewhere, leave a brief `pending` comment noting what still needs to change.
  - **Rejected approaches.** When a prior attempt (such as an alternative structure or framing) was tried or discussed and dropped in favor of the current version, add a brief source comment noting what was tried and why it was not chosen—without keeping the discarded draft text in full or inventing unconsidered alternatives.
  - **Summary comments.** Add concise overview comments explaining what a passage covers and its role only after the user confirms the storytelling is acceptable.
  - In comments you add or rewrite, omit review IDs, numbering, checklist labels, and volatile line numbers. Keep comments out of rendered text.
- When shortening, cut redundant material as a unit before trimming sentences throughout the paper, preserving topic sentences, transitions, and signposting. Do not comment out old or rewritten versions of manuscript prose to save history; rely on version control and delete superseded prose and unneeded redundant cuts directly. Extra content (such as material cut for length limits) may be kept only when it still helps authors or reviewers reading the source understand the passage: comment out short snippets in place with a brief factual label, or move large cut passages into a dedicated file written in the manuscript's own typesetting/source language (not Markdown) and leave a brief comment at the original location referencing the moved passage (using a stable heading or label, not volatile line numbers). Keep undecided material active and flag it for discussion. If the format lacks comments, supply the marked passage separately.
- Rely on version control, the current outline, and in-manuscript source comments (including `pending`, `stale`, and rejected-approach comments) instead of maintaining a separate `changes/` history or review log with review IDs.

## Check the draft and diff

- [ ] Every use has a sufficient prior definition; no circular dependencies remain; every definition has a substantive use.
- [ ] For a new method, the motivation poses a question its distinctive idea answers; problem and method challenges are distinct.
- [ ] The overview, examples, formal statements, and diagrams reflect the chosen sound design; discrepancies and defects are recorded.
- [ ] Proofs, sources, and data support the claims; empirical conclusions cover only the evaluated versions and conditions; extra resources and task selection are justified.
- [ ] Figures and tables have a clear purpose, labels, units, informative captions, and notes placed directly below tables.
- [ ] Topic sentences and transitions make the argument easy to follow; method examples close their subsections; adjectives have an established basis.
- [ ] The current outline matches the manuscript's heading order and each paragraph's central point.
- [ ] Comments follow the review-note, `stale`, `pending`, rejected-approach, summary-comment, and no-old-versions rules.

After every edit, compare the complete diff with the starting state and intended changes. Check for unexpected files, lost viewpoints, qualifications or signposting, unintended edits or deletions to comments (apart from intentionally rewritten resolved review notes and deleted typo-only notes), newly added commented-out draft versions, and unintended changes to meaning. Correct your own unintended edits, preserve concurrent work, and recheck the result.
