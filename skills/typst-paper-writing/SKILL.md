---
name: typst-paper-writing
description: >-
  Plan, draft, revise and review academic papers and theses in Typst.
  Use for manuscript structure, formal methods, evaluation, figures, citations,
  notation, multi-file authoring, review history and compilation.
license: MIT
---

# Typst paper writing

Build the argument around the contribution and the evidence needed to establish it.
Adapt the presentation to the venue, language, genre and audience.
Report conflicts with project or venue requirements.

## First read in a manuscript project

When you first read this skill for a manuscript project, read the project
instructions and add or update a short entry in the applicable `AGENTS.md`.
Direct future manuscript work to `$typst-paper-writing` and summarize the core
rules on definitions, evidence, challenge framing, review notes and keeping
`outline.typ` current. If the project is explicitly read-only, include the proposed
entry in the handoff.

## Scientific requirements

**Define before use. Use every definition.** Explain each technical concept before
the first statement that depends on it, including inside other definitions.
Trace every definition to a substantive use. Check both directions in reading
order across files, equations, algorithms and displays. Check the abstract and
other independently read material separately. A forward reference can defer
detail only after the reader has enough meaning for the current use.

**Choose the soundest design.** Compare the proposed method, implementation
and manuscript wherever they differ. Prefer theoretical soundness, then clarity
of presentation. Never derive the specification by mechanically copying the
code. Treat deviations as possible implementation defects. Record discrepancies
and their consequences for proofs and experiments. Keep proposed behavior,
proven guarantees, implemented capabilities and measured results distinct.
Never invent evidence, citations, experiments, capabilities or guarantees.

**Separate problem and method challenges.** In the motivation, identify what
any solution must address. In the overview, explain which additional difficulties
arise from specific design choices. Make the same distinction in
[motivating cases and diagrams](references/argument-and-story.md#link-motivating-cases-to-challenges).

**Tell the story in the order readers need.** Reorder, combine, split, rename or
abstract implementation steps when that improves the explanation. Preserve
scientific meaning and flag any material change to a claim, method, definition
or metric. For every change to framing or organization, record the previous
and new presentation, rationale, affected sections and scientific impact in
the project's decision history or `notes/story-changes.md`. Keep the current
outline and the history separately. Include the entry in a chat-only rewrite.

## Select guidance by task

Read the relevant references before working on that part of the manuscript.
Combine them when a change crosses topics. Resolve links from this skill.

| Task | Guidance |
| --- | --- |
| Motivation, challenges, outlines, prose, terminology or dependencies | [Argument and story](references/argument-and-story.md) |
| Overview, design choices, algorithms, formalization, guarantees or conflicting accounts | [Method and formalization](references/method-and-formalization.md) |
| Research questions, experiments, metrics or results | [Evaluation](references/evaluation.md) |
| Diagrams, evidence displays or captions | [Figures and tables](references/figures-and-tables.md) |
| Source support, bibliography or citation registry | [Citations](references/citations.md) |
| Typst source, project layout, shared styles, notation or builds | [Typst authoring](references/typst-authoring.md) |
| Story changes, comments, incremental revisions, backups or working records | [Revision and records](references/revision-and-records.md) |

## Workflow

1. **Inspect the scope.** Read project instructions, the entry point and affected
   neighboring sections, user drafts, outlines, definitions and relevant evidence.
   Identify protected files, the current argument and the documented build command.
   For review only, report findings without editing the manuscript or its records.
2. **Plan the argument.** Identify each section's role, claims, prerequisites and
   evidence. For evaluation, consult the research questions, metrics and evidence
   map. For an existing draft, create or refresh
   [the current manuscript outline](references/argument-and-story.md#maintain-outlinetyp)
   from the draft before planning changes. For a new paper, create `outline.typ`
   when the first manuscript content is drafted.
3. **Protect the sources.** Keep user-provided original drafts and protected outlines
   read-only. Edit a separate working manuscript. Never hand-edit managed bibliography
   exports, raw measurements, generated artifacts or designated read-only files.
   Before substantial deletion, condensation or replacement, save and verify the
   exact source in a recoverable archive outside the manuscript. If that fails,
   leave the passage intact and report the blocker.
4. **Revise within scope.** Work from the latest version. Treat user review comments
   as discussion items until their resolution is agreed. Apply already authorized
   changes without asking again. Follow the
   [review procedure](references/revision-and-records.md#review-comments-and-incremental-revision)
   to preserve feedback and record the rationale for each resolution beside the
   edited passage. Preserve earlier decisions and concurrent work. Avoid
   reformatting untouched prose.
5. **Keep `outline.typ` synced with the paper.** Whenever paper structure, section
   content or claims change, update `outline.typ` to match the current manuscript
   in the same revision. Update affected aliases, terms, symbols, citations,
   diagrams, evidence records and review statuses. Append the actual story
   changes to the history. Recheck dependencies after moves and deletions.

## Verify and report

Apply these checks to the work in scope. Flag dependencies that need unavailable
context or changes outside the requested scope.

- [ ] Every use has a sufficient prior definition. No circular dependencies remain.
- [ ] Every definition has a substantive use, including after reorganization.
- [ ] The overview, examples, formal statements and diagrams explain the chosen
      sound design. Discrepancies, potential defects and consequences are recorded.
- [ ] Proofs, sources and actual data support the claims. Empirical conclusions
      cover only the evaluated versions and conditions.
- [ ] Research questions are answerable and task selection is justified.
      Comparisons, metrics, oracles, aggregation and uncertainty are explicit
      where applicable. Results report exceptions.
- [ ] Figures and tables have a clear purpose, labels, units and informative captions.
- [ ] `outline.typ` matches the manuscript's heading order and each paragraph's
      central point, including the scope of its claims.
- [ ] The organization serves the argument. Each story change has a history entry
      and any change in meaning is explicit.
- [ ] Resolved feedback has a self-contained design note. Working records and
      review statuses are current. Substantial removals have verified backups.
      Protected files and unrelated changes are intact.

After source edits, build the actual entry point and check diagnostics, references,
terminology and the diff. Report unavailable prerequisites and unverified checks.
Skip rendered output inspection except when checking a specific figure.
Defer layout checks such as overflow, page breaks and float placement until
the content is stable and the final submission template is in use.

For reviews, prioritize findings by scientific impact with locations and concrete
fixes. For edits, report changed files, decisions, verification commands and results,
history and backup locations, resolved and open comments, and remaining scientific,
implementation or layout issues.
