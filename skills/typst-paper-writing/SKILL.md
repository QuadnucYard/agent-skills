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
rules on definitions, evidence, challenge framing, file layout (`main.typ`,
`template.typ`, `abstract.typ`), review notes and keeping
`outline.typ` current. If the project is explicitly read-only, include the proposed
entry in the handoff.

## Scientific requirements

**Introduce concepts early. Use every definition.** Preview each concept and its
purpose when framing the problem or outlining the relevant step. Give the
precise definition before the first statement that needs that precision,
including inside other definitions.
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

**Preserve the author's positions.** The draft establishes what to include.
Omissions imply no prohibitions. Keep the author's account where it already
expresses the point. Discuss new ideas separately. Obtain agreement before
adding substantive content or removing, weakening or replacing an author
position. Reorder or regroup steps for clarity while preserving their meaning.
Keep the current outline separate from the [record of changes](references/revision-and-records.md).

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
| Changes to the argument, cuts, comments, incremental revisions or working records | [Revision and records](references/revision-and-records.md) |

## Workflow

1. **Inspect the scope.** Read project instructions, `main.typ` (report conflicts
   if another entry point such as `paper.typ` is in use), `template.typ`,
   `abstract.typ` and affected neighboring sections, user drafts, outlines,
   definitions and relevant evidence.
   Identify protected files, the current argument and the documented build command.
   For review only, report findings without editing the manuscript or its records.
2. **Plan the argument.** Identify each section's role, claims, prerequisites and
   evidence. For evaluation, consult the research questions, metrics and evidence
   map. For an existing draft, create or refresh
   [the current manuscript outline](references/argument-and-story.md#maintain-outlinetyp)
   from the draft before planning changes. For a new paper, create `main.typ`,
   `template.typ`, `abstract.typ` and `outline.typ` when the first manuscript
   content is drafted; keep heavy text and template styling out of `main.typ`.
   Decide which details can be omitted before drafting or shortening. Preserve
   signposting. Give every paragraph a clear topic sentence. Put all method
   examples at the end of their respective subsections.
3. **Protect the sources.** Keep user-provided original drafts and protected outlines
   read-only. Edit a separate working manuscript. Never hand-edit managed bibliography
   exports, raw measurements, generated artifacts or designated read-only files.
   Do not comment out old versions of manuscript content to save history; rely on
   version control, delete superseded prose and unneeded cuts directly, and only
   comment out [extra content that helps understanding](references/revision-and-records.md#shorten-the-manuscript)
   (such as material cut for length limits). Leave pre-existing user commented-out
   blocks untouched and flag them for discussion.
4. **Revise within scope.** Work from the latest version. Keep unresolved review
   notes untouched as discussion items until their resolution is agreed. Apply
   already authorized changes without asking again. Follow the
   [comment and review procedure](references/revision-and-records.md#review-comments-and-incremental-revision):
   delete typo-only review notes once fixed, rewrite other resolved review notes
   into requirements (what to write and, where applicable, what not to write)
   instead of deleting them or keeping raw feedback in full, leave all other user
   comments untouched, mark outdated comments `stale`, mark deferred follow-up
   edits `pending`, and add passage-summary comments only after the user confirms
   the storytelling is acceptable. Avoid review IDs or numbering in comments.
   Preserve earlier decisions and concurrent work. Avoid reformatting untouched prose.
5. **Keep `outline.typ` synced with the paper.** Whenever paper structure, section
   content or claims change, update `outline.typ` to match the current manuscript
   in the same revision. Update affected aliases, terms, symbols, citations,
   diagrams, evidence records and review statuses. Record changes to the
   argument and unresolved findings in `changes/` or the project's equivalent.
   Recheck dependencies after moves and cuts.

## Verify and report

Apply these checks to the work in scope. Flag dependencies that need unavailable
context or changes outside the requested scope.

- [ ] Every use has a sufficient prior definition. No circular dependencies remain.
- [ ] Every definition has a substantive use, including after reorganization.
- [ ] For a new method, the motivation poses a question that its distinctive
      idea answers. Readers can tell what the idea enables and how the main
      mechanisms implement it.
- [ ] The overview, examples, formal statements and diagrams explain the chosen
      sound design. Discrepancies, potential defects and consequences are recorded.
- [ ] Proofs, sources and actual data support the claims. Empirical conclusions
      cover only the evaluated versions and conditions.
- [ ] Research questions are answerable and task selection is justified.
      Comparisons, metrics, oracles, aggregation and uncertainty are explicit
      where applicable. Results report exceptions. Claims about practical use
      account for the availability of extra resources or sensitivity to their
      quantity or quality.
- [ ] Figures and tables have a clear purpose, labels, units and informative captions.
- [ ] `main.typ` is the entry point (not `paper.typ`), `template.typ` and
      `abstract.typ` are separate files, and `main.typ` stays lightweight
      without heavy prose or styling.
- [ ] `outline.typ` matches the manuscript's heading order and each paragraph's
      central point, including the scope of its claims.
- [ ] Topic sentences and transitions make the argument easy to follow. Method
      examples close their subsections. Each adjective has an established basis.
- [ ] The change record distinguishes applied decisions from open findings.
      No new old draft versions are commented out, unresolved review notes remain
      untouched, typo-only notes are deleted after fixing, other resolved review
      notes are rewritten into requirements, other user comments are untouched,
      outdated comments are marked `stale`, deferred edits are marked `pending`,
      and added summary comments have confirmed storytelling.

After source edits, build `main.typ` (or the project's documented build command)
and check diagnostics, references and terminology. Always compare the full diff
against the starting state and intended edits. Check for unexpected files,
changes in meaning, lost viewpoints, qualifications or signposting, unintended
comment edits or deletions (beyond intentionally rewritten resolved review notes
and deleted typo-only notes), and edits to protected files. Correct your own
unintended changes, preserve concurrent work and recheck the result.
Report unavailable prerequisites and unverified checks.
Skip rendered output inspection except when checking a specific figure.
Defer layout checks such as overflow, page breaks and float placement until
the content is stable and the final submission template is in use.

For reviews, prioritize findings by scientific impact with locations and concrete
fixes. For edits, report changed files, decisions, verification commands and results,
change records, resolved and open comments, and remaining scientific,
implementation or layout issues.
