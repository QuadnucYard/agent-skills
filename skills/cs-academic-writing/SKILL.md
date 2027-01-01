---
license: MIT
name: cs-academic-writing
description: Academic and style standards for Computer Science and technical research papers (argument, definitions, formal methods, evaluation reporting, figures/tables, citations, and prose style). Explicitly scoped to CS/technical papers; not guaranteed to fit humanities or non-technical writing. Use when drafting, revising, or reviewing CS papers.
---

# CS Academic Writing

Centralized writing standards for **Computer Science and technical research papers** (systems, software engineering, PL/formal methods, algorithms, ML, and related empirical or theoretical venues). These standards are **not guaranteed to apply to humanities, legal, clinical, or other non-technical disciplines**; adapt section expectations when writing theory, survey, or qualitative CS papers.

Match the author's intended contribution, audience, language, and venue. Reading this skill never authorizes editing project files or `AGENTS.md`.

## Two-tier model: Academic vs. Style

Keep these two layers strictly separate during drafting and review:

- **Academic requirements** — Substantive rigor, logical validity, traceability, and evidence integrity. Violations can be **Critical, Major, or Minor defects** depending on impact.
- **Style and presentation requirements** — Readability, voice, paragraph polish, structure preferences, and display typography. Report these as **optional refinements** unless they create ambiguity, hide assumptions, or risk misinterpretation.

## Audience, venue, and ROI calibration (reviewing and writing)

When reviewing a paper or deciding how to revise it as a writer:

- **Distinguish target readers and venue reviewers.** Calibrate depth, formalism, and completeness to the target venue, readers, and paper positioning rather than applying another subcommunity's standards. For example, for an application paper at a non-PL-theory conference, do not pursue or demand theoretical completeness.
- **Evaluate ROI as both reviewer and writer.** Before recommending or adopting an addition, elaboration, or formal treatment, weigh its cost (space, formalism, reader cognitive load, and new review surface area) against its impact on the central claim and persuasiveness to target reviewers.
- **Defer cuts for length until the content is stable.** When drafting or reviewing, judge passages by how they help readers follow the argument. A provisional word or page count alone never justifies cutting signposts or other important sentences.
- **Directly suggest cutting hard-to-explain, low-importance concepts.** If a concept, nuance, or corner case is costly to explain and contributes little overall, recommend cutting it instead of expanding the exposition. Reviewers are unlikely to challenge a minor corner case that is not presented at all, whereas introducing and partially explaining it invites scrutiny—omit or cut only when doing so does not invalidate the central claim, evaluation, or stated guarantees.
- **Reject bad or low-ROI suggestions explicitly.** As a paper writer, do not blindly adopt every review suggestion: when a suggestion has poor ROI or conflicts with the target venue and positioning, reject it and explicitly record the rejection and rationale in source comments (see `$paper-writing-workflow`) to prevent similar suggestions from recurring.

## Select guidance by task

Read the relevant references before drafting, revising, or auditing that part of a paper. Combine references when a topic crosses layers. Resolve links from this skill.

| Layer | Task | Guidance |
| --- | --- | --- |
| Academic | Contribution, challenge framing, case-to-challenge mapping, definitions, model domains and scope, section roles | [Argument and definitions](references/argument-and-definitions.md) |
| Academic | Design/manuscript/implementation reconciliation, overview, general rules and specializations, iteration, convergence, formalization, guarantees | [Method and formalization](references/method-and-formalization.md) |
| Academic | Research questions, experimental setup, extra resources, metrics, oracles, bounded results | [Evaluation reporting](references/evaluation-reporting.md) |
| Academic | Figure/table claim alignment, unfavorable outcomes, encodings, method diagrams and data flow, prose role | [Figures and tables](references/figures-and-tables.md) |
| Academic | Claim-level source support, original sources, citation roles, metadata verification | [Citations](references/citations.md) |
| Style | Paragraph/section flow, method-example placement, prose/voice, adjectives, acronyms, emphasis, formulas/notation, captions, table notes | [Style and presentation](references/style-and-presentation.md) |

## Boundaries with related skills

- **Agent manuscript workflow** (`AGENTS.md` registration, author-decision preservation, review-note/comment lifecycle, cuts, outline/citation records, semantic line breaks, post-edit diff audit, targeted figure checks): use `$paper-writing-workflow`.
- **Typst authoring** (project layout, templates, `#let` aliases, math syntax, `//` comment syntax, `notes/cut.typ`, builds): pair with `$typst-paper-writing`.
- **Experiment design, execution audits, and anomaly investigations**: use `$experiment-design-and-audit`. This skill covers only how evaluation claims, setup, metrics, and results are *presented and bounded* in the paper.
- **Review and mentoring protocols**: use `$seminar-supervisor` for rigorous critique of papers or non-paper artifacts, and `$weekly-research-mentor` for group-meeting updates (both reference this skill via compact checklists).

## Verification checklist

### Academic requirements (substantive defect candidates)

- [ ] Contribution, gap vs. closest prior work, problem vs. method challenges, and explicit case-to-challenge mapping are clear.
- [ ] Rigor, formalism, and revision decisions match target readers/reviewers and pass ROI (low-ROI concepts cut; bad suggestions rejected).
- [ ] Every use has a sufficient prior definition; no circular dependencies remain; every definition has a substantive downstream use; abstract, displays, and supplements remain locally intelligible.
- [ ] Each concept or motivation readers must recall is established earlier in the manuscript. Flag missing explanations at the first use that depends on them.
- [ ] Readers can explain what the representation enables, how it differs from prior work, and which general rule each case instantiates.
- [ ] For iterative methods, readers can trace one update, identify the stopping condition, and derive the outputs. The paper justifies any convergence claim.
- [ ] Overview, formal statements, examples, and diagrams reflect the chosen sound design; discrepancies with the implementation are classified and traced; proposed, proven, implemented, and measured claims stay distinct.
- [ ] RQs map cleanly to claims, comparisons, metrics, oracles, evidence, and qualified conclusions; task selection and metric non-redundancy are justified; extra resources and asymmetries are disclosed or qualified.
- [ ] Proofs, sources, and data support the claims; ties, losses, uncertainty, failures, and costs are reported alongside gains; no findings, methods, alternatives, or citations are fabricated.
- [ ] Figures and tables have a clear claim, comparable axis, labels, units, non-color-only encoding, distinct zero/missing/N/A/timeout values, accurate diagrams, and an argumentative role in prose.
- [ ] Method diagrams distinguish operations, states, and data. Grouping, scope, and feedback paths match the method.
- [ ] Citations attach to the exact claim they support, prefer original sources, distinguish roles, avoid stuffing, and have verified metadata.

### Style and presentation (optional refinements unless meaning is obscured)

- [ ] Paragraphs have one identifiable topic sentence. Adjacent sentences make changes of subject clear. Method examples are grouped at the end of their respective subsections (after all subsubsections).
- [ ] Comparable experiments follow a consistent presentation order; result paragraphs open with the direct answer/outcome; broader implications stay in Discussion.
- [ ] Adjectives are used sparingly and grounded; conditions stay close to claims; voice distinguishes authorial actions (`We`) from artifact behavior; prior work is discussed neutrally.
- [ ] Canonical names stay consistent; acronyms are defined on first relevant use; italics and bold text are used sparingly.
- [ ] Prose is preferred for simple conditions and formulas for dependencies/calculations; recurring notation is concise and unambiguous.
- [ ] Table orientation/precision aid comparison; captions stay concise and descriptive; table notes sit directly below the table, outside the caption.
