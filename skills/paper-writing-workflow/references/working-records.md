# Working records and bibliography workflow

Keep the records relevant to the task synchronized with the paper. Reuse existing equivalent files; do not duplicate documentation for its own sake.

Do **not** maintain a separate `changes/` history or review log with review IDs unless a project explicitly requires one; rely on version control, the current outline, and in-manuscript comments instead.

## Current outline

Keep a working outline document outside the published manuscript (for example, `notes/outline.md`, `notes/outline.typ`, or the project's existing outline location) for inspecting the current argument.

- Follow the reading order of the assembled paper. Mirror its section and subsection hierarchy, and place paragraph summaries under their corresponding headings in the same order.
- Write one concise sentence per paragraph that states the point it makes or the claim it supports. For a definition or transition, state what it establishes or connects. Preserve qualifications that affect a claim's scope. Write the summary in terms specific enough to reveal what the paragraph actually contributes.
- Read the outline by itself to check whether the claims build on one another, whether a section advances the argument, and where the paper repeats a point or leaves a gap. Record proposed moves or new claims in planning notes until the manuscript incorporates them.
- Sync the outline in the same revision whenever the paper's structure, section content, or claims change. Add, remove, move, or rewrite entries to match the edited paper. Compare the affected sections and their entries in reading order before handing off the revision.
- When changing framing or organization, also note any tried-and-rejected approach briefly in source comments (see [Revision, comments, and cuts](revision-comments-and-cuts.md#author-decisions-and-incremental-revision)).

## Bibliography and citation registry

- If a bibliography is managed externally, add missing entries to an editable supplemental file. For corrections, prefer a reproducible patch that generates a replacement export; a controlled in-memory transformation is acceptable when it is explicit and maintainable. Load the patched version instead of its unpatched counterpart, not both. Check duplicate keys and verify metadata against the source. Never mutate the managed original.
- Keep a standalone citation registry outside the published manuscript when tracking citation roles across a long draft. Store keys as literal text, include every cited key (with separate roles if it supports multiple claims), and update it whenever a citation is added, removed, moved, or repurposed—including in captions and appendices. Remove stale usages; keep historical notes separately if needed.
- Follow the venue and typesetting tool's citation spacing, grouping, and numbering rules. Let the typesetting system generate citation numbers.

## Working record contents

Keep the current outline active by default; add the remaining records only when they help the manuscript.

| Record | Minimum useful contents |
| --- | --- |
| Current outline | Current section hierarchy and one sentence per paragraph identifying its central point or claim, in manuscript order |
| Design discrepancies | Competing accounts, evidence, chosen semantics, rationale, defects, affected claims, and reruns |
| Citation registry | Citation key, locations, exact claim(s) supported, role of the source, verification status or caveat |
| Symbols | Printed symbol, alias, meaning, domain, scope, definition location, first dependent use, and substantive uses |
| Terminology | Canonical term, variants, meaning, scope, definition location, first dependent use, and substantive uses |
| Evaluation plan | RQ, design, data, configurations, dependencies, missing evidence, rerun status |
| Evaluation claims | RQ and claim, metric, comparison, evidence location/table/figure, limitations, and status |
