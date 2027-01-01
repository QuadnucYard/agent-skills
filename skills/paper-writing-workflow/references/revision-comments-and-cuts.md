# Revision, comments, and manuscript cuts

Version control preserves source history. [Working records](working-records.md) covers the current outline and active tables. Use in-manuscript comments (including `pending`, `stale`, and rejected-approach comments) rather than maintaining a separate `changes/` directory or review log.

## Author decisions and incremental revision

1. Read the user's feedback in context. Keep unresolved review notes and all non-review user comments untouched; never edit or delete them. The draft establishes what to include. Silence about an alternative implies no prohibition. Keep the user's explanation where it already makes the point.
2. Evaluate incoming suggestions for ROI as a writer against the paper's audience and venue (see `$cs-academic-writing`). Reject bad or low-ROI suggestions (or recommend rejecting them when resolving a user review note) and record the rejection in a source comment (step 4). Discuss unresolved suggestions, conflicts and proposed substantive additions separately. Obtain agreement before adding substantive material or removing, weakening or replacing an author position, including when evidence calls it into question. A direct instruction or prior approval covers that specific change. Apply independent approved edits without asking again.
3. Work from the latest version. Make the smallest coherent change, including required cross-file updates. Carry forward earlier decisions and preserve open questions. Skip review IDs, numbering and separate review logs unless the project explicitly uses them.
4. Handle in-manuscript comments according to their role (keeping comments out of rendered text):
   - **Unresolved review notes.** Keep untouched as open discussion items until resolution is agreed.
   - **Typo-only review notes.** Delete directly once the typo is fixed.
   - **Other resolved review notes.** Never delete outright or leave the raw review comment in full. Once discussion agrees on the resolution, rewrite the comment in place into clear requirements stating what to write and, where applicable, what not to write (for example, if a review says a phrasing is poor and discussion finds the right approach, rewrite it to state how the passage should and should not be written). Include only agreed requirements; do not invent extra rationale or unagreed prohibitions.
   - **Other user comments.** Do not modify or delete any user comment outside resolved review notes. Do not delete pre-existing user commented-out blocks unprompted; flag them for discussion instead.
   - **Stale comments.** If edits make a user comment or a previously confirmed summary comment outdated, mark it `stale` without deleting or rewriting the user's original text.
   - **Pending edits.** When a change implies a deferred follow-up edit elsewhere (for example, revising an earlier section requires updating a later section together in a subsequent pass), add a brief `pending` comment noting what remains to update.
   - **Rejected approaches and suggestions.** When an earlier attempt (such as an alternative structure or framing) was tried or discussed and dropped, or when a review suggestion is rejected (e.g., for poor ROI), add a brief source comment stating what was tried or suggested, why it was rejected, and (where applicable) why the current choice was kept—preventing similar suggestions from recurring—without keeping discarded prose in full or inventing unconsidered alternatives.
   - **Recall comments.** Whenever a passage assumes a concept or motivation explained elsewhere, add a factual source comment beside the use. Name what readers must recall and point to the earlier passage using a stable label or a heading with a specific paragraph or example. Verify the target again after moves, renames, or cuts. These factual pointers need no storytelling approval.
   - **Logic and summary comments.** Add these only after the user confirms the passage's role in the argument. In every logic note (such as `[Logic]`), state **what this passage must establish** and **what it must avoid or defer** according to the agreed review. Make both instructions specific to this passage. Name where deferred material belongs when agreed. If the review sets no exclusion, say so without inventing one. Keep tentative suggestions and unresolved questions in their review notes.
   - In comments you add or rewrite, omit review IDs, numbering, checklist labels, and volatile source line numbers (such as `R-001`, `H1`, `M4`, `L2`, `draft.typ:941`, or `object.rs:469`).

For example, a review of a fictional listening study might yield this logic note.

```typst
// [Logic] Define when each listening trial starts and ends so readers can compare durations.
// Leave participant recruitment to the study design section. Avoid discussing results here.
```

A separate recall comment can point to an earlier definition and motivation.

```typst
// <sec-trials> defines the duration of a listening trial.
// <sec-pilot> explains why the comparison excludes pauses between trials.
```

## Shorten the manuscript

While the structure, claims, or evidence are still changing, revise for clarity and relevance. Remove repetition when it helps readers, but never cut an important sentence just to save space. For example, keep a signpost that explains why the next section follows from a result, even if it introduces no new claim.

Once the content is stable, assess the paper against the applicable word or page limit. If cuts are needed, first identify what the argument needs and what can go. Prefer cutting an entire digression or repeated explanation to shaving words from every paragraph. Preserve topic sentences, transitions, signposting, necessary evidence and qualifications. Removing incidental detail is within scope when it leaves the author's points intact. Keep undecided content active and raise the question separately.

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

Check that no newly commented-out draft versions appear in the source, no large cut passages clutter the active source inline, any moved passages are referenced from their original locations, no user comments were altered unintentionally, and retained points still appear. Compare the full diff against the starting state for unexpected changes, especially missing transitions, altered claims, comments, unintended reflows and unrelated edits. Correct your own unintended edits, preserve concurrent work and check again.
