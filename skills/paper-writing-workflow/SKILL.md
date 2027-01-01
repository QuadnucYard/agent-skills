---
license: MIT
name: paper-writing-workflow
description: Personal workflow for collaborating with an AI agent to draft, revise, shorten, and maintain academic manuscripts across formats (LaTeX, Typst, etc.). Covers AGENTS.md registration, author-decision preservation, review-note and comment lifecycle, length-limit cuts, outline and citation records, semantic line breaks, post-edit diff audits, and targeted figure checks.
---

# Paper Writing Workflow

Operational workflow for collaborating with an AI agent on a manuscript across formats (LaTeX, Typst, or other source-based systems).

Pair this skill with:
- **`$cs-academic-writing`** for Computer Science / technical paper academic and style standards.
- **`$typst-paper-writing`** when authoring in Typst (or the project's documented conventions for LaTeX/other formats).

## First read in a manuscript project

When you first read this skill for a manuscript project, read the project instructions and add or update a short entry in the applicable `AGENTS.md`. Direct future manuscript work to `$paper-writing-workflow` (plus `$cs-academic-writing` for CS/technical papers and `$typst-paper-writing` if Typst), and summarize the core rules on author-decision preservation, comment/review-note handling, cuts, outline maintenance, and diff-friendly editing. If the project is explicitly read-only, include the proposed entry in the handoff.

## End-to-end editing workflow

1. **Inspect the project.** Read the entry point, affected sections, figures, the current outline (e.g., `notes/outline.<ext>`), documented build commands, and protected files (including read-only managed `.bib` exports and raw measurements). For review-only tasks, report findings without editing source files or records.
2. **Preserve author decisions and scope.** Follow [Revision, comments, and cuts](references/revision-comments-and-cuts.md): evaluate incoming suggestions for ROI (rejecting bad ones with explicit source comments), obtain agreement before adding substantive material or dropping, weakening, or replacing an author position, apply independent approved edits without re-asking, and discuss unresolved feedback separately.
3. **Edit cleanly and diff-friendly.**
   - **Start each sentence on a new source line** in new or modified prose. When a sentence is too long for one line, also break after a semicolon, colon, or other punctuation that marks a natural boundary, such as a comma between clauses. Keep blank lines between paragraphs, preserve the rendered prose, and leave untouched paragraphs as they are.
   - When a passage relies on a concept or motivation it does not explain locally, add a source comment at the use pointing to the earlier definition or rationale. If the paper never established it, flag a writing defect and identify where readers first need the explanation.
   - Defer cuts for word or page limits until the paper's content is stable. Never remove signposts or other important sentences just to shorten a draft.
   - In every logic note, state what the passage must establish here and what it must avoid or defer, based on the agreed review. Follow [Revision, comments, and cuts](references/revision-comments-and-cuts.md) for comment handling and shortening.
   - Never hand-edit managed bibliography exports, raw measurements, generated artifacts, or designated read-only files.
   - When multiple agents or contributors edit, assign nonoverlapping sections where practical, coordinate shared-file edits, re-read files before writing, merge rather than overwrite unrelated changes, and run an integration build.
4. **Sync working records.** Follow [Working records](references/working-records.md) to keep the current outline, citation registry (if used), and any active working records synced in the same revision whenever structure, section content, claims, or citations change. Do not maintain a separate `changes/` history or review log.
5. **Build and run targeted figure checks.** Run the project's documented build command and check diagnostics, unresolved references/citations, stale terminology, and broken imports. Skip full PDF inspection, page rasterization, and screenshot reviews except for **targeted figure checks**: when checking a figure's visual correctness, inspect only the relevant rendered figure or crop (label legibility, arrow direction, alignment, and absence of clipping). Leave placement on the page and manuscript-wide overflow checks for the stable paper in its final template. For edits confined to prose, references or captions, use the source and compiler diagnostics.
6. **Audit the full diff.** After every edit, compare the complete diff against the starting state and intended changes. Check for unexpected files, lost viewpoints, qualifications or signposting, unintended edits or deletions to comments (apart from intentionally rewritten resolved review notes and deleted typo-only notes), newly added commented-out draft versions, unintended reflows, and unintended changes to meaning. After revising a model, check that its definitions, differences from prior work, and independent design choices still appear where readers need them. Correct your own unintended edits, preserve concurrent work, and recheck the result.

## Workflow verification checklist

- [ ] `AGENTS.md` directs future manuscript edits to `$paper-writing-workflow` (plus `$cs-academic-writing` for CS/technical papers and a format skill if applicable), or a proposed entry was included for a read-only project.
- [ ] Author positions and protected files are preserved; substantive additions/removals have agreement.
- [ ] Each new or edited sentence starts on a fresh source line. Long sentences also break at natural punctuation boundaries. Untouched paragraphs retain their original wrapping.
- [ ] Every passage that relies on an earlier definition or motivation has a source comment pointing to it. Each target still establishes the required context before the passage in reading order.
- [ ] Comments follow the review-note, `stale`, `pending`, rejected-approach/suggestion, confirmed summary-comment, no-review-ID, and no-old-versions rules.
- [ ] Each logic note records both sides of the agreed review. The passage makes the required point and respects the stated exclusions.
- [ ] Length-limit cuts keep short snippets inline with a brief factual label, move large passages to `notes/cut.<ext>` (manuscript's own typesetting language, not Markdown), and leave a reference comment in place.
- [ ] Current outline matches the manuscript's heading order and each paragraph's central point; citation registry (if used) matches actual cited keys; no separate `changes/` log was created.
- [ ] Complete diff audited; build/source checks ran (or unavailable prerequisites were reported).
