# Revision and working records

## Preserve the story behind each revision

Before changing the framing, explanatory decomposition, order or role of any part of the paper, capture the current presentation. This applies even without an original outline, a review comment or a change in scientific meaning.

- Keep intended changes in planning notes. After applying a change, sync [`outline.typ`](argument-and-story.md#maintain-outlinetyp) with the manuscript and append a separate entry to the project's decision history when the story or organization changes. Use `notes/story-changes.md` if there is no equivalent. Keep it outside the published manuscript.
- Record the revision or date, previous and new story or organization, rationale, affected sections or displays, and consequences for meaning, evidence and implementation correspondence. Explicitly identify presentation-only changes. Link relevant review items or discrepancy notes.
- Preserve earlier entries when reversing or superseding a decision. A current outline, source diff or brief handoff alone cannot explain the history. Routine wording edits that preserve framing and organization need no entry.
- For a chat-only rewrite, return the complete entry with the revision. For read-only review, identify proposed changes and missing records in the findings without writing files.

### Example entry

**Revision 4 — Overview, Method and Figure 2**

- **Before** The overview followed the prototype's queue operations.
- **After** The overview establishes the reachability invariant, illustrates it on a path, then explains the queue as one way to maintain it.
- **Reason** Readers can now see why each update preserves the invariant before encountering scheduling details.
- **Impact** Presentation only. The update rule, proof obligations, execution order and measured variant are unchanged.

## Review comments and incremental revision

The user may leave review questions, suggestions, or objections as Typst source comments, or provide feedback in successive messages. Preserve their intent and distinguish discussion from authorization to edit.

1. Read the comment and enough surrounding text to understand its concern; identify affected claims, definitions, sections, or evidence.
2. Discuss the issue with the user. Explain the interpretation, proposed change, rationale, and meaningful alternatives or tradeoffs when relevant. Do not silently implement an unresolved suggestion. An explicit, unambiguous approval or direct instruction to apply the specific change counts as agreement; do not require duplicate confirmation.
3. After agreement, apply the smallest coherent change, including explicitly necessary cross-file consistency fixes. If a proposed change would materially alter a scientific claim, the scope of the requested revision, or another accepted decision, discuss that dependency before changing it.
4. Preserve unresolved comments. For resolved feedback, archive the user's original wording verbatim along with the decision, status and actual change. Leave a [design note](#design-notes-for-resolved-feedback) beside the affected text, including for feedback received in chat.
5. For each incremental feedback batch, start from the latest working version, identify new, superseded, and still-open items, and carry forward previous decisions. Apply independent approved edits even if other comments remain open. If feedback conflicts with an earlier decision or is ambiguous in a material way, clarify only that part. Avoid rewriting unaffected passages or restarting the manuscript from the original draft.

Track one current status in the review log (Open, Agreed, Applied, Verified or Deferred). Mark an item Verified only after checking the change. Deferred items remain open. Skip review items for routine edits.

### Design notes for resolved feedback

Replace the resolved discussion in the manuscript with a note that states the problem, why the revision addresses it and which alternative would reintroduce it. Follow the [source comment rules](typst-authoring.md#diff-friendly-writing) so the note stands on its own. Move it with the claim. If the passage disappears, place the note where the same mistake could recur.

```typst
// NOTE: The earlier wording implied a guarantee for all inputs.
// Keep “observed on both tasks” because the experiments cover only those tasks.
// Avoid “always succeeds” unless a proof establishes the general claim.
```

## Backups before substantial deletion

- Before deleting, condensing, or replacing a substantial passage (e.g., a complete paragraph, multiple sentences carrying substantive content, a subsection, a figure/table body, or an entire file), save the exact pre-edit content. When in doubt, back it up. Ordinary typographical fixes need no separate backup.
- Store backups in a designated non-published location such as `notes/deletions/`, or the project's existing archival area. Use unique names or append-only records; never overwrite earlier backups. Include the original path, section/label or nearby anchor, date/revision identifier, reason, and related review ID if applicable. Preserve Typst source, comments, citations, and relevant context, not only rendered text or a summary.
- Create and verify the backup before making the destructive edit. Version control can supplement this record, but do not rely on an unstaged diff, an assumed commit, or a remote history alone. Do not use destructive history operations. If no recoverable backup can be made, leave the affected passage intact and report the blocker.
- Keep the archive out of all manuscript includes and publication artifacts. Mention backup locations in the handoff so the user can inspect or restore the deleted material. Do not restore archived text into the manuscript without authorization.

## Working records

Keep the records relevant to the task synchronized with the paper. Reuse existing equivalent files; do not duplicate documentation for its own sake.

| Record | Minimum useful contents |
| --- | --- |
| `outline.typ` | Current section hierarchy and one sentence per paragraph identifying its central point or claim, in manuscript order |
| Story history | One entry per narrative or organizational change, as described above |
| Design discrepancies | Competing accounts, evidence, chosen semantics, rationale, defects, affected claims and reruns |
| Citation registry | Citation key, locations, exact claim(s) supported, role of the source, verification status or caveat |
| Symbols | Printed symbol, alias, meaning, domain, scope, definition location, first dependent use and substantive uses |
| Terminology | Canonical term, variants, meaning, scope, definition location, first dependent use and substantive uses |
| Evaluation plan | RQ, design, data, configurations, dependencies, missing evidence, rerun status |
| Evaluation claims | RQ and claim, metric, comparison, evidence location/table/figure, limitations and status |
| Review log (if used) | Stable review ID, original comment, source location, agreement, status and implemented change |
| Deletion archive | Exact removed source, original location, revision/date, reason, related review ID |
