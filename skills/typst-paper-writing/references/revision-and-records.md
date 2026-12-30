# Revision and working records

## Record changes to the argument

Use the manuscript project's `changes/` or equivalent decision history. Keep it outside the published paper. Version control preserves source history. [`outline.typ`](argument-and-story.md#maintain-outlinetyp) describes the current argument.

- Compare the argument before and after the revision. Record how sections were reorganized, which points were added, removed, merged or given less weight, and which claims or findings need correction. Include changes in framing even when the underlying method is unchanged.
- For each decision, give the date or revision, affected sections, previous and revised position or organization, rationale, impact on evidence or interpretation, and agreement status. Distinguish applied changes from open problems and proposed adjustments. Preserve superseded decisions and link related evidence where helpful.
- Skip routine wording edits and copies of removed source. For a chat-only revision, return the relevant entry with the rewrite. For read-only review, report findings without editing records.

### Example entry

**Revision 4 — Overview and Method**

- **Applied as agreed.** The overview now introduces the reachability invariant. The queue operations moved to Method so readers can understand the invariant before seeing how the queue maintains it. The update rule and proof are unchanged.
- **Open.** The prototype stops after two rounds. Its timings may describe a different algorithm from the one in the proof. Check the measured configuration before revising the performance claim.

## Review comments and incremental revision

1. Read the user's feedback in context. Keep unresolved review notes and all non-review user comments untouched; never edit or delete them. The draft establishes what to include. Silence about an alternative implies no prohibition. Keep the user's explanation where it already makes the point.
2. Discuss unresolved suggestions, conflicts and proposed substantive additions separately. Obtain agreement before removing, weakening or replacing an author position, including when evidence calls it into question. A direct instruction or prior approval covers that specific change. Apply independent approved edits without asking again.
3. Work from the latest version. Make the smallest coherent change, including required cross-file updates. Carry forward earlier decisions and preserve open questions. Skip review IDs, numbering and separate review logs unless the project explicitly uses them.
4. Handle in-manuscript comments according to their role, following the [source conventions](typst-authoring.md#diff-friendly-writing):
   - **Unresolved review notes.** Keep untouched as discussion items until resolution is agreed.
   - **Typo-only review notes.** Delete directly once the typo is fixed.
   - **Other resolved review notes.** Never delete outright or leave the raw review comment in full. Once discussion agrees on the resolution, rewrite the comment in place into clear requirements stating what to write and, where applicable, what not to write (for example, if a review says a phrasing is poor and discussion finds the right approach, rewrite it to state how the passage should and should not be written). Include only agreed requirements; do not invent extra rationale or unagreed prohibitions.
   - **Other user comments.** Do not modify or delete any user comment outside resolved review notes. Do not delete pre-existing user commented-out blocks unprompted; flag them for discussion instead.
   - **Stale comments.** If edits make a user comment or a previously confirmed summary comment outdated, mark it `stale` without deleting or rewriting the user's original text.
   - **Pending edits.** When a change implies a deferred follow-up edit elsewhere (for example, revising an earlier section requires updating a later section together in a subsequent pass), add a brief `pending` comment noting what remains to update.
   - **Summary comments.** You may add concise overview comments explaining what a passage is about and what role it serves in the argument, but only after the user confirms that this storytelling is acceptable. Do not add unconfirmed summary or logic comments.

## Shorten the manuscript

First identify what the argument needs and what can go. Prefer cutting an entire digression or repeated explanation to shaving words from every paragraph. Preserve topic sentences, transitions, signposting, necessary evidence and qualifications. Removing incidental detail is within scope when it leaves the author's points intact. Keep undecided content active and raise the question separately.

Do not comment out old or rewritten versions of manuscript content to save history—rely on version control and delete superseded prose and unneeded redundant cuts directly. Commenting out in place is allowed only for extra content (for example, material cut due to length limits) that still helps authors or reviewers reading the source understand the passage; add a brief factual label without adding new rationale or prohibitions. Do not delete pre-existing user commented-out blocks unprompted; flag them for discussion.

```typst
// Cut for length limit; retained as intuition for the traversal.
// Consider the second traversal from the same root...
```

Check that no new old draft versions are commented out in the source, no user comments were altered unintentionally, and retained points still appear. Compare the full diff against the starting state for unexpected changes, especially missing transitions, altered claims, comments and unrelated edits. Correct your own unintended edits and check again.

## Working records

Keep the records relevant to the task synchronized with the paper. Reuse existing equivalent files; do not duplicate documentation for its own sake.

| Record | Minimum useful contents |
| --- | --- |
| `outline.typ` | Current section hierarchy and one sentence per paragraph identifying its central point or claim, in manuscript order |
| `changes/` | Changes to the argument and organization, reasons, effects, decisions and open problems |
| Design discrepancies | Competing accounts, evidence, chosen semantics, rationale, defects, affected claims and reruns |
| Citation registry | Citation key, locations, exact claim(s) supported, role of the source, verification status or caveat |
| Symbols | Printed symbol, alias, meaning, domain, scope, definition location, first dependent use and substantive uses |
| Terminology | Canonical term, variants, meaning, scope, definition location, first dependent use and substantive uses |
| Evaluation plan | RQ, design, data, configurations, dependencies, missing evidence, rerun status |
| Evaluation claims | RQ and claim, metric, comparison, evidence location/table/figure, limitations and status |

A separate review log is optional and usually unnecessary; rely on in-manuscript comments and `changes/` instead, and avoid review IDs or numbering unless a project explicitly requires them.
