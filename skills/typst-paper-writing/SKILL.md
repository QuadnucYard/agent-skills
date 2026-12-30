---
name: typst-paper-writing
description: >-
  Author, organize, and compile academic papers and theses in Typst.
  Use alongside academic-paper-writing for Typst project layout, templates,
  modular aliases, citations, math syntax, builds, and source checks.
license: MIT
---

# Typst paper writing

Use this skill alongside `$academic-paper-writing`:
- Follow **`$academic-paper-writing`** for all general academic paper-writing requirements (argument and story, definitions, method/formalization reconciliation, evaluation, figures and tables, citation evidence, outlines, revision records, and comment/review-note rules).
- Follow **this skill** and [Typst authoring](references/typst-authoring.md) for Typst-specific project layout, syntax, modular authoring, builds, and source checks.

Report conflicts with project or venue requirements.

## First read in a manuscript project

When you first read this skill for a manuscript project, read the project instructions and add or update a short entry in the applicable `AGENTS.md`. Direct future manuscript work to `$typst-paper-writing` and `$academic-paper-writing`, and summarize the Typst file layout (`main.typ`, `template.typ`, `abstract.typ`, `outline.typ`) alongside the core writing rules from `$academic-paper-writing`. If the project is explicitly read-only, include the proposed entry in the handoff.

## Typst workflow

1. **Inspect the Typst project.** Read `main.typ` (report conflicts if another entry point such as `paper.typ` is in use), `template.typ`, `abstract.typ`, affected `sections/` and `figures/` files, `notes/outline.typ` (or the project's existing outline path), and the documented build command. Identify protected files, including read-only managed `.bib` exports. For review only, report findings without editing source files or records.
2. **Keep the layout modular.** Follow [Typst authoring](references/typst-authoring.md#manuscript-organization):
   - Keep `main.typ` lightweight as the entry point only (template setup, metadata, includes, bibliography).
   - Put venue styling in `template.typ`, the abstract in `abstract.typ`, shared aliases/helpers in `common.typ`, section prose in `sections/`, and nontrivial table/figure bodies in `figures/`.
   - For a new paper, create `main.typ`, `template.typ`, `abstract.typ`, and `notes/outline.typ` (or the project's existing outline location) when drafting the first manuscript content.
   - Keep working notes, `notes/outline.typ`, and `notes/citations.typ` outside the published manuscript.
3. **Protect Typst sources and edit cleanly.** Follow the diff-friendly writing, comment syntax, and source protection rules in [Typst authoring](references/typst-authoring.md#diff-friendly-writing) and the full comment/review-note policy in `$academic-paper-writing`. Never hand-edit managed bibliography exports, raw measurements, generated artifacts, or designated read-only files. Avoid reformatting untouched prose.
4. **Sync `outline.typ` and `citations.typ`.** Whenever structure, section content, claims, or citations change, update `outline.typ` and `citations.typ` (if used) in the same revision.
5. **Build and check.** Run the project's documented build command (or `typst compile main.typ`) and check diagnostics, unresolved references/citations, aliases, imports, and terminology.

## Typst verification checklist

Run this alongside the general verification checklist in `$academic-paper-writing`:

- [ ] `main.typ` is the entry point (not `paper.typ`), `template.typ` and `abstract.typ` are separate files, and `main.typ` stays lightweight without heavy prose or styling.
- [ ] `outline.typ` is synced with the manuscript's heading order and paragraph points; `citations.typ` (if used) matches actual cited keys.
- [ ] Shared `#let` aliases, `@label` references, `#include`/`#import` paths, and math grouping (`$a_b (c)$` where needed) compile cleanly with no unresolved references or citations.
- [ ] One-sentence-per-line formatting is applied to new/modified prose without reflowing untouched paragraphs.
- [ ] Source edits preserve protected files and follow `$academic-paper-writing` comment/review rules (no new old draft versions commented out, large length-limit cuts stored in `notes/cut.typ` and referenced in place rather than commented out inline, unresolved review notes untouched, typo-only notes deleted after fixing, other resolved review notes rewritten into requirements, other user comments untouched, outdated comments marked `stale`, deferred edits marked `pending`, rejected approaches briefly noted in source comments, added summary comments confirmed).

Skip rendered output inspection except for targeted figure checks. Defer layout checks such as overflow, page breaks, and float placement until the content is stable in the final submission template. Report changed files, build/check commands and results, unavailable prerequisites, and remaining issues.
