# Typst authoring and source conventions

## Manuscript organization

Use the existing structure when adequate. For a new or substantially reorganized manuscript, prefer the following layout; create optional files only when they serve a real purpose. No fixed venue, section list, or research domain is assumed.

```text
paper.typ                 # Entry point, venue template, section order, bibliography
common.typ                # Shared aliases, notation, reusable helpers
sections/                 # One .typ file per top-level section
figures/                  # Figure/table bodies and optional shared formatting helpers
references/
  managed.bib             # Read-only external export (actual location may differ)
  supplemental.bib        # Editable entries absent from managed sources
  patched.bib             # Optional generated correction; never edit manually
data/                     # Raw or derived research data, kept distinguishable
notes/
  original-draft.*        # Protected source, if supplied; preserve its original path if needed
  outline.typ             # Current section hierarchy and paragraph summaries
  story-changes.md        # History of changes to the argument and organization
  citations.typ           # Standalone citation-usage registry
  symbols.md              # Notation reference
  terminology.md          # Canonical terminology
  evaluation-plan.md      # Planned experiments, missing evidence, reruns
  evaluation-claims.md    # RQ/claim-to-evidence mapping
  deletions/              # Recoverable pre-edit text for substantial removals
  review-log.md           # Original feedback and status unless tracked elsewhere
```

- Compose sections with `#include`; import shared definitions explicitly in each dependent file. Do not assume imports in the entry point are inherited by included files.
- Keep section prose separate from nontrivial table/figure bodies. Keep the caption, label, and `#figure` wrapper near the relevant discussion. Put reusable drawing and table-formatting helpers in shared modules.
- Store raw observations independently of derived summaries. Prefer loading structured data with `json` or `csv`, or generating derived data through a reproducible script, instead of copying numbers into prose and table cells. Do not create fake values to make a build succeed.
- Do not include working notes or the citation registry in the published manuscript. Keep temporary build output outside the manuscript sources where practical.
- When multiple agents or contributors edit, assign nonoverlapping sections where practical, coordinate shared-file edits, re-read files before writing, merge rather than overwrite unrelated changes, and run an integration build. A change to a shared definition is a manuscript-wide change.

## Modular source and aliases

Use shared `#let` definitions for recurring technical names, method and baseline names, benchmark names, variant labels, and nontrivial or rename-prone mathematical notation. Define each shared alias once. Readers still need an explanation in the manuscript. Do not create aliases for ordinary prose or every local mathematical variable. Keep presentation separate from semantic definitions when useful.

Extract recurring styles into shared functions named for their purpose. For example, define `#let rule-name(body) = smallcaps(body)` once and use `#rule-name[Assign]` in prose, rule headings and tables. Change the function when the venue changes the style.

Illustrative files:

```typst
// common.typ
#let method-name = [Proposed Method]
#let baseline-name = [Reference Method]
#let score-est = $S_"est"$
```

```typst
// sections/method.typ
#import "../common.typ": *

= Method <sec-method>

// [Logic] Connect the estimate to the selection rule.
For each candidate, #method-name estimates its probability of success.
We denote this estimate by #score-est and select the candidate with the highest #score-est.
```

```typst
// sections/evaluation.typ
#import "../common.typ": *

= Evaluation <sec-evaluation>

// [Logic] Identify the comparison that tests the scoring rule.
The #baseline-name selects a candidate uniformly at random.
We compare its success rate with that of #method-name on the same candidate sets in @tab-comparison.

#figure(
  include "../figures/comparison.typ",
  kind: table,
  caption: [Fraction of selections that succeed for each method.],
) <tab-comparison>
```

```typst
// paper.typ (illustrative fragment, not a complete paper)
#include "sections/method.typ"
#include "sections/evaluation.typ"
#bibliography(("references/managed.bib", "references/supplemental.bib"))
```

A figure/table file should return its body without duplicating the surrounding numbered figure. Use stable descriptive labels and `@label` references, not hard-coded section, figure, table, or equation numbers. Choose explicit `kind` when automatic inference is unreliable. Respect the existing template and bibliography style.

## Math notation and syntax

- Check frequent expressions for crowded subscripts and superscripts. Consider a short distinct symbol for a recurring quantity with fixed indices. State the shorthand's scope and preserve indices that distinguish varying quantities.
- Distinguish math mode, markup mode, and code mode. Use named aliases directly in math when appropriate, and `#alias` in markup. Use quoted math text or `op(...)` for multi-letter notation as appropriate.
- Avoid the subscript/function-call parsing trap: if the intended expression is a subscripted symbol followed by an ordinary parenthesized argument, use `$a_b (c)$` or explicit grouping, rather than `$a_b(c)$`, where the parentheses may bind to the subscript or be parsed as a math call. Preserve intentional Typst calls such as `frac(a, b)`; do not globally insert spaces before parentheses.
- Use the manuscript's existing Typst version, template, and packages. Consult the official documentation for unfamiliar or version-sensitive syntax. Avoid new dependencies unless they provide a clear benefit.

## Diff-friendly writing

- Use one sentence per source line for new or modified prose. Split very long sentences at natural clause boundaries if helpful. Use blank lines between paragraphs; do not introduce unintended line breaks in rendered prose. Do not reflow untouched paragraphs.
- Precede each new or modified argumentative body paragraph with `// [Logic] ...` summarizing its role in the argument. Preserve or update existing logic comments. Use `// NOTE:` for technical caveats. Follow the [design note guidance](revision-and-records.md#design-notes-for-resolved-feedback) when recording a review resolution.
- Write self-contained source comments. Keep ephemeral review IDs, checklist numbers and volatile source line numbers such as `R-001`, `H1`, `M4`, `L2`, `draft.typ:941` and `object.rs:469` out of all comments. Keep any needed references in the review log and keep source comments out of rendered text.

## Build and check the source

- Run the project's documented build command, or `typst compile paper.typ` when that is the entry point. Check relevant diagnostics, unresolved references/citations, labels, imports, and syntax. Use the configured project root and environment. Do not alter the environment or weaken settings merely to hide a failure.
- Search affected files for stale terminology, old aliases, broken references, duplicate definitions and inconsistent notation. Check the diff for unintended reflows, protected file changes, and unrelated edits.
- Use compiler diagnostics and source checks for routine work. Skip PDF inspection, page rasterization and screenshot reviews. For a targeted figure check, follow [figure guidance](figures-and-tables.md).
- Draft text and templates change frequently. Defer overflow, pagination, column balancing and float placement checks until the manuscript is stable in the final template. Avoid manual breaks or spacing adjustments to fit a provisional layout.
- If Typst, fonts, packages, data or other prerequisites are unavailable, report what was checked and why compilation was not verified. Do not claim success without running the build.

## Reference documentation

Consult these when needed; local project conventions and the installed version still matter.

- [Typst syntax](https://typst.app/docs/reference/syntax/)
- [Typst math](https://typst.app/docs/reference/math/)
- [Typst bibliography](https://typst.app/docs/reference/model/bibliography/)
- [Typst figure](https://typst.app/docs/reference/model/figure/)
- [Typst table guide](https://typst.app/docs/guides/tables/)
