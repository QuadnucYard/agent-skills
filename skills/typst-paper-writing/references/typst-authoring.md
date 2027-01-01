# Typst authoring and source conventions

## Manuscript organization

Require `main.typ` as the entry point (not `paper.typ`), `template.typ` for the venue template and document styling, and `abstract.typ` for the abstract. Use the existing structure for the remaining files when adequate, and report conflicts with existing project or venue requirements. For a new or substantially reorganized manuscript, prefer the following layout; create optional files only when they serve a real purpose. No fixed venue, section list, or research domain is assumed.

```text
main.typ                  # Required entry point: template setup, metadata, includes, bibliography
template.typ              # Required venue template, page setup, styling and formatting rules
abstract.typ              # Required abstract text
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
  citations.typ           # Standalone citation-usage registry
  cut.typ                 # Optional: large passages cut for length limits (Typst, not Markdown)
  symbols.md              # Notation reference
  terminology.md          # Canonical terminology
  evaluation-plan.md      # Planned experiments, missing evidence, reruns
  evaluation-claims.md    # RQ/claim-to-evidence mapping
```

- Keep `main.typ` lightweight as the entry point only: import and apply `template.typ`, supply minimal metadata, include `abstract.typ` and `sections/` files, and load the bibliography. Do not put body prose, the abstract text, long metadata blocks, or lengthy template/styling definitions in `main.typ`.
- Compose `abstract.typ` and sections with `#include` (passing `abstract: include "abstract.typ"` when the template expects an argument), and apply `template.typ` via `#import` / `#show`. If `template.typ` exposes a parameter for the bibliography, pass it there instead of adding a trailing `#bibliography(...)` at the end of `main.typ`. Import shared definitions explicitly in each dependent file, including `abstract.typ`; do not assume imports in `main.typ` are inherited by included files.
- Keep section prose separate from nontrivial table/figure bodies. Keep the caption, label, and `#figure` wrapper near the relevant discussion. Put reusable drawing and table-formatting helpers in shared modules.
- Store raw observations independently of derived summaries. Prefer loading structured data with `json` or `csv`, or generating derived data through a reproducible script, instead of copying numbers into prose and table cells. Do not create fake values to make a build succeed.
- Keep working notes and the citation registry outside the published manuscript. Keep temporary build output outside the manuscript sources where practical.
- When multiple agents or contributors edit, assign nonoverlapping sections where practical, coordinate shared-file edits, re-read files before writing, merge rather than overwrite unrelated changes, and run an integration build. A change to a shared definition is a manuscript-wide change.

## Modular source and aliases

- Use shared `#let` definitions for recurring technical names, method and baseline names, benchmark names, variant labels, and nontrivial or rename-prone mathematical notation. Define each shared alias once. Readers still need an explanation in the manuscript. Do not create aliases for ordinary prose or every local mathematical variable. Keep presentation separate from semantic definitions when useful.
- Default to Typst `_emph_` for first introductions of important technical terms and `*strong*` for meaningful paragraph lead-ins, table headers, or key result labels. Do not bold routine prose or italicize every occurrence of a term. Use mathematical typography according to its semantics and the venue.
- For `notes/citations.typ`, use a standalone Typst markup registry (headings, lists, or a simple table). Store keys as literal text, e.g. `` `source-key` ``, rather than requiring a bibliography just to review the registry.
- Respect established citation spacing. A default for adjacent shorthand references is `word~@key-a@key-b` when compatible with the style and Typst version. Use a nonbreaking space before the group. Follow the venue's style and let Typst generate citation numbers.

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

For each candidate, #method-name estimates its probability of success.
We denote this estimate by #score-est and select the candidate with the highest #score-est.
```

```typst
// sections/evaluation.typ
#import "../common.typ": *

= Evaluation <sec-evaluation>

The #baseline-name selects a candidate uniformly at random.
We compare its success rate with that of #method-name on the same candidate sets in @tab-comparison.

#figure(
  include "../figures/comparison.typ",
  kind: table,
  caption: [Fraction of selections that succeed for each method.],
) <tab-comparison>
```

```typst
// main.typ (illustrative fragment, not a complete paper)
#import "template.typ": paper

#show: paper.with(
  title: [Paper Title],
  abstract: include "abstract.typ",
)

#include "sections/method.typ"
#include "sections/evaluation.typ"
// Omit this trailing call when template.typ accepts a bibliography parameter.
#bibliography(("references/managed.bib", "references/supplemental.bib"))
```

Use stable descriptive labels and `@label` references, not hard-coded section, figure, table, or equation numbers. Choose explicit `kind` when automatic inference is unreliable. Respect the existing template and bibliography style.

## Figure sources

A file in `figures/` can use either style.

- **Function with a standalone demo.** Define a function that returns the figure body, such as `#let pipeline() = $A -> B$`, and call `#pipeline()` at the top level so the file renders on its own. In the manuscript, use `#import "../figures/pipeline.typ": pipeline` and pass `pipeline()` to `#figure`. Importing the function leaves the demo out of the manuscript.
- **Direct content.** Write the figure body at the top level. The manuscript passes `include "../figures/pipeline.typ"` directly to `#figure`, as in the table example above.

In both styles, keep the numbered `#figure` wrapper, caption, and label in the consuming document. Let the consumer fit the body to the available space. Never auto-scale the figure or fit it to a page or column inside the figure file. Inherit typography from the consumer or shared template and avoid hard-coded local settings such as font sizes.

## Math notation and syntax

- Typst has no macros. `#let` binds names to values, and functions operate on evaluated arguments without substituting source text.
- Check frequent expressions for crowded subscripts and superscripts. Consider a short distinct symbol for a recurring quantity with fixed indices. State the shorthand's scope and preserve indices that distinguish varying quantities.
- Distinguish math mode, markup mode, and code mode. Use named aliases directly in math when appropriate, and `#alias` in markup. Use quoted math text or `op(...)` for multi-letter notation as appropriate.
- Write `$f_a (x)$` to keep `(x)` outside the subscript. In `$f_a(x)$`, the entire `a(x)` is the subscript. After `#let fa = $f_a$`, write `$fa(x)$` without the space. The alias already holds the complete expression, so the subscript ends at `a`.
- Write braces directly in math mode, as in `${x, y}$`. They need no TeX-style escaping.
- Use the manuscript's existing Typst version, template, and packages. Consult the official documentation for unfamiliar or version-sensitive syntax. Avoid new dependencies unless they provide a clear benefit.

## Diff-friendly writing

Follow `$paper-writing-workflow` for semantic line breaks, comment/review-note lifecycle, and manuscript cutting policy. Use the following Typst-specific syntax:

- Use Typst `//` line comments for manuscript source comments, keeping them out of rendered text.
- For short extra snippets kept inline, prefix each line with `//`. For large passages cut due to length limits, store them in `notes/cut.typ` (Typst source, not Markdown) and leave a brief reference comment using a stable label:

```typst
// Cut for length limit; retained as intuition for the traversal.
// Consider the second traversal from the same root...
```

```typst
// Large passage cut for length limit; see notes/cut.typ (<cut-traversal-walkthrough>).
```

## Build and check the source

- Run the project's documented build command, or `typst compile main.typ` when using the default entry point. Check relevant diagnostics, unresolved references/citations, labels, imports, and syntax. Use the configured project root and environment. Do not alter the environment or weaken settings merely to hide a failure.
- Search affected files for stale terminology, old aliases, broken references, duplicate definitions and inconsistent notation. Check the diff for unintended reflows, protected file changes, and unrelated edits.
- Use compiler diagnostics and source checks for routine work. Skip PDF inspection, page rasterization, and screenshot reviews except for targeted figure checks (see `$paper-writing-workflow`).
- Draft text and templates change frequently. Defer overflow, pagination, column balancing and float placement checks until the manuscript is stable in the final template. Avoid manual breaks or spacing adjustments to fit a provisional layout.
- If Typst, fonts, packages, data or other prerequisites are unavailable, report what was checked and why compilation was not verified. Do not claim success without running the build.

## Reference documentation

Consult these when needed; local project conventions and the installed version still matter.

- [Typst syntax](https://typst.app/docs/reference/syntax/)
- [Typst math](https://typst.app/docs/reference/math/)
- [Typst bibliography](https://typst.app/docs/reference/model/bibliography/)
- [Typst figure](https://typst.app/docs/reference/model/figure/)
- [Typst table guide](https://typst.app/docs/guides/tables/)
