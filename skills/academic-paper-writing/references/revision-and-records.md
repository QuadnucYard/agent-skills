# Revision and working records

Version control preserves source history. [The current outline](argument-and-story.md#maintain-a-current-outline) describes the current argument. Use in-manuscript comments (including `pending`, `stale`, and rejected-approach comments) rather than maintaining a separate `changes/` directory or review log.

## Review comments and incremental revision

1. Read the user's feedback in context. Keep unresolved review notes and all non-review user comments untouched; never edit or delete them. The draft establishes what to include. Silence about an alternative implies no prohibition. Keep the user's explanation where it already makes the point.
2. Discuss unresolved suggestions, conflicts and proposed substantive additions separately. Obtain agreement before removing, weakening or replacing an author position, including when evidence calls it into question. A direct instruction or prior approval covers that specific change. Apply independent approved edits without asking again.
3. Work from the latest version. Make the smallest coherent change, including required cross-file updates. Carry forward earlier decisions and preserve open questions. Skip review IDs, numbering and separate review logs unless the project explicitly uses them.
4. Handle in-manuscript comments according to their role (keeping comments out of rendered text):
   - **Unresolved review notes.** Keep untouched as discussion items until resolution is agreed.
   - **Typo-only review notes.** Delete directly once the typo is fixed.
   - **Other resolved review notes.** Never delete outright or leave the raw review comment in full. Once discussion agrees on the resolution, rewrite the comment in place into clear requirements stating what to write and, where applicable, what not to write (for example, if a review says a phrasing is poor and discussion finds the right approach, rewrite it to state how the passage should and should not be written). Include only agreed requirements; do not invent extra rationale or unagreed prohibitions.
   - **Other user comments.** Do not modify or delete any user comment outside resolved review notes. Do not delete pre-existing user commented-out blocks unprompted; flag them for discussion instead.
   - **Stale comments.** If edits make a user comment or a previously confirmed summary comment outdated, mark it `stale` without deleting or rewriting the user's original text.
   - **Pending edits.** When a change implies a deferred follow-up edit elsewhere (for example, revising an earlier section requires updating a later section together in a subsequent pass), add a brief `pending` comment noting what remains to update.
   - **Rejected approaches.** When an earlier attempt (such as an alternative structure or framing) was tried or discussed and dropped in favor of the current version, add a brief source comment stating what was tried, why it was not adopted, and why the current choice was used—without keeping the discarded prose in full or inventing alternatives that were never tried or discussed.
   - **Summary comments.** You may add concise overview comments explaining what a passage is about and what role it serves in the argument, but only after the user confirms that this storytelling is acceptable. Do not add unconfirmed summary or logic comments.
   - In comments you add or rewrite, omit review IDs, numbering, checklist labels, and volatile source line numbers.

## Shorten the manuscript

First identify what the argument needs and what can go. Prefer cutting an entire digression or repeated explanation to shaving words from every paragraph. Preserve topic sentences, transitions, signposting, necessary evidence and qualifications. Removing incidental detail is within scope when it leaves the author's points intact. Keep undecided content active and raise the question separately.

Do not comment out old or rewritten versions of manuscript content to save history—rely on version control and delete superseded prose and unneeded redundant cuts directly. Extra content (for example, material cut due to length limits) may be retained only when it still helps authors or reviewers reading the source understand the passage:
- **Short snippets.** Comment out in place with a brief factual label without adding new rationale or prohibitions.
- **Large cut passages.** Do not comment them out inline, as that clutters the manuscript source and hurts readability. Move them centrally into a dedicated file outside the published manuscript written in the manuscript's own typesetting/source language (not Markdown, e.g., `.typ` for Typst or `.tex` for LaTeX), organized under stable headings or labels, and leave a brief comment at the original location referencing that passage (avoid volatile line numbers).

Do not delete pre-existing user commented-out blocks unprompted; flag them for discussion. If the format lacks comments, supply the marked passage separately.

```text
// Cut for length limit; retained as intuition for the traversal.
// Consider the second traversal from the same root...
```

```text
// Large passage cut for length limit; see notes/cut.<ext> (section: Traversal walkthrough).
```

Check that no new old draft versions are commented out in the source, no large cut passages clutter the active source inline, any moved passages are referenced from their original locations, no user comments were altered unintentionally, and retained points still appear. Compare the full diff against the starting state for unexpected changes, especially missing transitions, altered claims, comments and unrelated edits. Correct your own unintended edits and check again.

## Working records

Keep the records relevant to the task synchronized with the paper. Reuse existing equivalent files; do not duplicate documentation for its own sake.

| Record | Minimum useful contents |
| --- | --- |
| Current outline | Current section hierarchy and one sentence per paragraph identifying its central point or claim, in manuscript order |
| Design discrepancies | Competing accounts, evidence, chosen semantics, rationale, defects, affected claims and reruns |
| Citation registry | Citation key, locations, exact claim(s) supported, role of the source, verification status or caveat |
| Symbols | Printed symbol, alias, meaning, domain, scope, definition location, first dependent use and substantive uses |
| Terminology | Canonical term, variants, meaning, scope, definition location, first dependent use and substantive uses |
| Evaluation plan | RQ, design, data, configurations, dependencies, missing evidence, rerun status |
| Evaluation claims | RQ and claim, metric, comparison, evidence location/table/figure, limitations and status |

Do not maintain a separate `changes/` history or review log with review IDs unless a project explicitly requires one; rely on version control, the current outline, and in-manuscript comments instead.
