---
name: typst-paper-writing
description: >-
  Author, organize, and compile academic papers and theses in Typst.
  Use alongside cs-academic-writing and paper-writing-workflow for Typst
  project layout, templates, modular aliases, citations, math syntax,
  builds, and source checks.
license: MIT
---

# Typst paper writing

Use this skill alongside `$cs-academic-writing` and `$paper-writing-workflow`:
- Follow **`$cs-academic-writing`** for CS/technical academic and style standards.
- Follow **`$paper-writing-workflow`** for the agent editing workflow (`AGENTS.md`, author-decision preservation, comment/review-note lifecycle, cuts, outline/record sync, semantic line breaks, post-edit diff audits, and targeted figure checks).
- Follow **this skill** and [Typst authoring](references/typst-authoring.md) only for Typst-specific project layout, modular authoring, math and comment syntax, builds, and source checks.

Report conflicts with project or venue requirements.

## First read in a manuscript project

When you first read this skill for a manuscript project, read the project instructions and add or update the `AGENTS.md` entry defined by `$paper-writing-workflow` to also reference `$typst-paper-writing` and summarize the Typst file layout (`main.typ`, `template.typ`, `abstract.typ`, `notes/outline.typ`). If the project is explicitly read-only, include the proposed entry in the handoff.

## Typst workflow

1. **Inspect the Typst project.** Read `main.typ` (report conflicts if another entry point such as `paper.typ` is in use), `template.typ`, `abstract.typ`, affected `sections/` and `figures/` files, `notes/outline.typ` (or the project's existing outline path), and the documented build command. Identify protected files, including read-only managed `.bib` exports. For review only, report findings without editing source files or records.
2. **Keep the layout modular.** Follow [Typst authoring](references/typst-authoring.md#manuscript-organization):
   - Keep `main.typ` lightweight as the entry point only (template setup, metadata, includes, bibliography).
   - Put venue styling in `template.typ`, the abstract in `abstract.typ`, shared aliases/helpers in `common.typ`, section prose in `sections/`, and nontrivial table/figure bodies in `figures/`.
   - For a new paper, create `main.typ`, `template.typ`, `abstract.typ`, and `notes/outline.typ` (or the project's existing outline location) when drafting the first manuscript content.
   - Keep working notes, `notes/outline.typ`, `notes/citations.typ`, and `notes/cut.typ` outside the published manuscript.
3. **Apply Typst syntax and source conventions.** Follow [Typst authoring](references/typst-authoring.md#diff-friendly-writing) for `//` comment syntax and `notes/cut.typ`, and follow `$paper-writing-workflow` for the editing workflow, comment policy, and diff-friendly line formatting. Never hand-edit managed bibliography exports, raw measurements, generated artifacts, or designated read-only files.
4. **Sync Typst working records.** Whenever structure, section content, claims, or citations change, update `notes/outline.typ` and `notes/citations.typ` (if used) in the same revision.
5. **Build and check.** Run the project's documented build command (or `typst compile main.typ`) and check diagnostics, unresolved references/citations, aliases, imports, and terminology.

## Typst verification checklist

Run this alongside the checklists in `$cs-academic-writing` and `$paper-writing-workflow`:

- [ ] `main.typ` is the entry point (not `paper.typ`), `template.typ` and `abstract.typ` are separate files, and `main.typ` stays lightweight without heavy prose or styling.
- [ ] Shared `#let` aliases, `@label` references, and `#include`/`#import` paths compile cleanly with no unresolved references or citations.
- [ ] [Figure sources](references/typst-authoring.md#figure-sources) expose a function with a standalone demo or directly includable content. The consumer handles fitting, and figures inherit typography without hard-coded font sizes.
- [ ] Check [math notation](references/typst-authoring.md#math-notation-and-syntax) for arguments accidentally included in subscripts and unnecessary brace escapes.
- [ ] `notes/outline.typ` and `notes/citations.typ` (if used, literal keys) match the Typst manuscript.
- [ ] Source comments use `//` syntax, and any large Typst cuts moved per `$paper-writing-workflow` live in `notes/cut.typ` (not Markdown) with a `<cut-...>` reference comment in place.
- [ ] Protected files were untouched; build/check commands and results, unavailable prerequisites, and remaining issues are reported.

For targeted figure checks and deferred layout checks, follow `$paper-writing-workflow`.
