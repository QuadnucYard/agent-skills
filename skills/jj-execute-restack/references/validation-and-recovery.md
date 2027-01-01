# Validation And Recovery

## Required validation

For Rust, use `cargo-cache-pool` to select output directories. Give each
independent revision comparison fresh private target and build directories.
Release any session ticket before removing the workspace.

Apply validation to the requested scope. A completed partial port is checked
against its selected-feature target; unrelated deferred work and its missing
dependencies do not block it. Selected work still requires its prerequisites.

For a full rebuild with an explicit presence-only suffix waiver, the contract
in [scope and safety](scope-and-safety.md#partial-porting-and-presence-only-suffixes)
overrides the whole-stack gates and definition of done below. Apply full
per-commit review/checks and target comparison to `FOCUS_TIP` against
`FOCUS_EXPECTED_TIP`. Preserve the focus bookmark while the result bookmark
reaches the full `CLEAN_TIP`. For the suffix require contribution presence and
source/ref preservation accounting, not behavior checks, design review, or
validated full-tip comparison. Known suffix failures/conflicts or waived checks
do not block this requested delivery and must be reported as unverified.
Do not let suffix work rewrite the validated prefix without invalidating and
rechecking affected prefix evidence. Report the verified scope, full rebuilt
scope, waiver, skipped checks, and deferred prerequisites separately.

For a behavior-preserving mainline, verify the recorded baseline contract at
every retained boundary. Reject any feature/fix that changes it, even when
folded into a refactor or present in the source. If residual behavior was removed
from the source, use the independently prepared extraction target for the tree
comparison. Audit each preserved residual against its branch parent and run its
relevant checks,
verify its fresh bookmark and absence from mainline ancestry, and report its
source mapping and branch point separately. Account for unimplemented residual
recommendations without creating commits. Tree equality alone does not prove behavior
preservation, and baseline defects are not permission to change that baseline.

Compare the clean tip to `EXPECTED_TIP`: the independently prepared integration
target for another destination base (composing extraction when requested), the
extraction target for same-base exclusions, otherwise `ORIGINAL_TIP`. `ORIGINAL_TIP` is
the corrected full source when fixes exist, otherwise the pre-fix source.

```sh
jj diff --from "$EXPECTED_TIP" --to "$CLEAN_TIP" --summary
jj diff --from "$EXPECTED_TIP" --to "$CLEAN_TIP" --git
```

Exact tree equality is unnecessary when the full diff is explained by
[recorded restack cleanup](#cleanup-during-a-restack). Verify the correction
against its source evidence and clean owner. Investigate any unexplained hunk.

With fixes or extraction, inspect the complete pre-fix-to-corrected,
corrected-to-target, and pre-fix-to-clean diffs. These must account separately
for authorized fixes, exclusions, adaptations, and cleanup, with no unexplained
hunks.
Check retained behavior and interactions and absence of excluded entry points.
Verify the target was prepared and validated independently of clean history;
matching a target copied from the rebuilt tip proves nothing. Never claim
equality to a full-source tree when extraction intentionally changes it.

For another destination base, verify the pinned destination and inspect
destination-to-target as well as source-to-target diffs. Account separately for
inherited destination changes, fully/partially ported or superseded work,
remaining contributions, and planned adaptations/fixes/exclusions. Verify skip evidence, dependency substitutions,
destination fixes/removals, and behavior against the actual parent contracts.
Do not use final-tree equality to excuse replaying already supplied changes or
resurrecting obsolete implementations. Report the destination, integration
target, and skip mapping alongside the source and clean identities.

Compare the rebuilt sequence to the semantic timeline recorded during analysis.
Every meaningful incremental
feature, migration or compatibility stage, deprecation, and intentional
removal must appear at an appropriate clean commit, including states no longer
present in `OLD_TIP`. For every omitted original state, verify the recorded
finding that it was fixup noise, invalid partial work, an authorized feature
exclusion, or otherwise not an intended reviewable milestone.

Also require:

```sh
jj log -r "conflicts() & ($NEW_STACK)"
jj log -r "empty() & ($NEW_STACK)"
jj log -r "$NEW_STACK" --no-graph \
  -T 'commit_id.short() ++ " " ++ description.first_line() ++ "\\n"'
```

Conflicts must be absent. Empty commits need an intentional explanation.
Descriptions must not leave standalone `fix`, `fixup`, `wip`, `typo`, or
review-follow-up commits, and every description must be well formatted in the
repository's commit-message convention (see "Descriptions" in
`reconstruction.md`). Review every clean commit from oldest to newest:
inspect its diff, check parent dependencies, and run the narrowest relevant
build/test/type checks. Do not claim intermediate validity if a check was
not run or cannot be run.

This final pass confirms, but does not replace, the manual gate performed
immediately after each rebuilt commit was created. Every rebuilt slice must
have a recorded commit-by-commit review. There is no valid batch review of a
slice. If a later squash, absorb, split, or conflict resolution changes an
already reviewed commit's content or parent tree, its prior validation is stale;
repeat the full protocol for every affected commit and descendant before
continuing the rebuild. For description-only rewrites, prove unchanged content
and parent trees, record old-to-new exact identities, and recheck descriptions,
graph, and refs. Carry forward applicable behavior evidence explicitly; rerun
checks dependent on revision metadata or changed execution conditions. A new
commit hash alone does not invalidate content-based behavior evidence.

## Cleanup during a restack

Correct stale docs and claims against the behavior at the owning commit. Remove
unsupported claims. Undo incidental churn, including by restoring comments or
blank lines that the source history or rebuild dropped without a purpose.
Check the surrounding change and original history. For example, if a refactor
deleted a still-accurate comment incidentally, keep the comment where it applies
after the refactor. Preserve intentional removals and meaningful syntax or
migration changes.

Fold cleanup into the owning rebuilt commit. Record the affected hunk or claim,
the evidence that it is stale or incidental, the intended correction, and its
owner in the plan or execution record before applying it. For completed owners,
use a verified correction child and revalidate affected commits. If an owner is
in the retained prefix, start the rebuilt suffix there and keep the original
revision intact. This cleanup is part of the restack. Changes to runtime
behavior, compatibility, or feature scope still require explicit authorization.

## Per-commit check protocol

For each clean commit, from oldest to newest:

1. Manually read the complete diff against the commit's actual clean parent;
   do not rely on `--stat`, summaries, tests, or tree equivalence as a proxy.
   Confirm that every hunk belongs to the stated purpose and that no expected
   hunk is missing. Fix stale documentation or claims and undo incidental
   comment and blank-line churn under the cleanup rules above. Check for
   code added in one place and moved later, including within the same file;
   add it at its final location in the introducing commit instead. Keep an
   intermediate location only when a required migration or compatibility stage
   needs it. Resolve these issues before accepting the commit, even when final
   trees match. Reject fixture-only commits unless they add new fixtures to
   establish baseline behavior or contain a large test change with several new
   test modules. Harness or test-execution changes are not fixture-only.
   Otherwise, keep fixtures with the implementation they test.
   Reject documentation-only commits, especially at the tip, unless their
   documentation has an independent purpose and could land separately. Move
   dependent documentation to the commit that owns it.
2. Confirm every referenced symbol,
   schema, generated file, and test fixture is provided by the parent or the
   commit itself. Confirm each new item has its intended use at this boundary.
   If its first real consumer arrives later, move the item and its wiring to
   that boundary or combine the dependent changes.
3. Confirm which semantic milestone the commit realizes and compare its tree
   and behavior with the relevant original milestone evidence. Exact trees need
   not match when boundaries were intentionally redesigned, but the capability
   and transition must be accounted for.
4. Check the commit at that revision in an isolated working state (for example
   with the repository's established `jj edit`/`jj new` workflow). The
   original tag pins the old tip and the clean bookmark identifies the rebuilt
   tip, so checking out an intermediate commit cannot lose either endpoint.
5. Run checks proportional to the change: focused unit tests first, then the
   relevant integration tests and build/type checks. Review behavior and design
   adoption; do not spend review on formatting or lint.
   A refactor must run behavior/regression tests, not only compilation.
6. Record the review conclusion, exact commands, and outcomes. A failed,
   skipped, or not-manually-reviewed commit blocks the next milestone and
   completion. Repair the owning commit and recheck affected descendants;
   a passing tip cannot excuse a broken intermediate commit.

At minimum, the oldest rebuilt commit must build against `REBUILD_BASE`; every
later commit must build against its immediate clean parent. Inspect the retained
prefix for unchanged IDs and coherent behavior, and report relevant existing
validation evidence or gaps. If a commit cannot be
validated independently, split it differently or keep it with the dependency
it requires.

Verify the original commit-ID list is unchanged, that `jj tag list` still
shows `ORIGINAL_TAG` on the recorded original tip, and that `jj bookmark list`
shows `CLEAN_BOOKMARK` on `CLEAN_TIP` when a clean bookmark was created. Inspect
the final graph and confirm the
clean stack is a separate suffix rooted at `REBUILD_BASE`. For same-base rebuilding, its intersection
with the original range must be exactly the recorded retained prefix; no
original suffix commit may appear in the rebuilt suffix. A same-base
history-only restack requires a rebuilt suffix. Extraction can end at
`REBUILD_BASE` with no rebuilt suffix and an optional fresh result bookmark.
Verify the target comparison and account for every exclusion in that case.

For another destination base, exclude destination ancestry when computing the
new suffix; source commits already inherited there are not reconstruction
rewrites. When all work is supplied or superseded, `CLEAN_TIP=REBUILD_BASE` is
a valid completed integration after target verification and complete skip
accounting. Preserve the destination and all original IDs/refs in either case.

Inspect the full graph:

```sh
jj log -r "$BASE | ($BASE..$ORIGINAL_TIP) | ($BASE..$CLEAN_TIP)"
```

## Failure handling

### A reconstruction operation creates a conflict

Follow [conflict resolution](conflict-resolution.md) for classification,
candidate generation, and correction children. Apply the per-commit protocol
above to every rewritten owner and affected descendant before continuing.

### An original revision was mutated

Stop immediately. Inspect the operation log and patch, then undo only the
offending operation if that is safe in the current repository:

```sh
jj op log
jj op show -p
jj undo
```

The safety tag keeps pointing at the pre-rewrite commit, so use it to prove
exactly what was rewritten. Re-check full original commit IDs before
resuming. If the state cannot be proved, stop and report the uncertainty.

### The wrong revisions were duplicated

Do not incorporate original suffix revisions into the rebuilt suffix.
The explicitly recorded unchanged prefix remains shared and untouched. Abandon only the
newly created duplicates after confirming the exact targets through the
recorded source-to-new mapping, then rebuild from a freshly verified plan.

### The final diff contains unexplained changes

Inspect the full diff and locate dropped, duplicated, mis-split, mis-absorbed,
or conflict-resolved hunks. Repair only duplicate or newly reconstructed
revisions and repeat all validation. Do not declare success with an
unexplained difference.

### An intermediate commit is invalid

Do not hide the dependency. Rebuild the stack from the first affected commit
in a corrected order: move the required foundation earlier in the build,
split the dependent portion, keep inseparable changes together, or merge
them. Re-run checks from the first affected commit onward. For a purely local
repair of content this workflow produced — a split's assembly, a conflict
resolution, a new commit — create a new change on top of the affected
duplicate, fix it there, verify, and squash it into the duplicate per the
operating contract in `SKILL.md`; never edit the duplicate in place. A
behavior defect in preserved original content requires an authorized fix.
Apply documentation and incidental diff cleanup under the rules above.

## Report

State the pre-fix and corrected source tips, base, `REBUILD_BASE`, retained prefix and rebuilt
suffix counts, clean tip, the safety tag and clean bookmark with their target
short jj change IDs, original and clean commit counts, fixups folded or
distributed across multiple destinations, preserved semantic milestones,
justified omitted states, splits, reorders, checks run, and the final target diff
with evidence and owners for each cleanup delta. Include evidence of
original-commit preservation and remaining caveats. Never expose a
commit ID/Git hash in the report or other user-facing output; identify each
reported revision with at least its short jj change ID and enough role/ref
context to disambiguate it. A result is not complete until every item is
evidenced or explicitly marked unverified.

For extraction, also report retained/excluded features, dependency adaptations,
target tag and identity, full-source-to-target delta audit, and the audited
clean-to-target result. Distinguish source defects, reconstruction defects,
plan/scope errors, and evidence gaps; the execution report is input to a post-restack review, not
proof that it passed. Such a review reads both histories and actual parent
boundaries, reuses only still-valid evidence, and makes no mutations.

## Definition of done

- When reconstruction occurred, the clean stack is reachable under the new
  clean bookmark.
- The original tip and every original commit ID remain reachable unchanged,
  pinned by the safety tag.
- Existing bookmarks and tags, including the pre-fix and corrected source tags,
  were not moved or deleted.
- The original safety tag still targets the exact original tip. If a clean
  bookmark was created, it targets `CLEAN_TIP`; a clean bookmark is optional
  when no suffix was rebuilt. Extraction to `REBUILD_BASE` still meets the
  target contract.
- The complete final diff against the comparison target is accounted for by
  verified restack cleanup. The complete diff from the source is accounted
  for by fixes, extraction, destination integration, and cleanup as applicable.
  Preserve integration/extraction target tags and their preparation evidence.
- Every meaningful incremental state in the original semantic timeline has a
  validated clean destination, including features absent from the final tree;
  every omission has an explicit evidence-backed justification.
- The clean stack has no unexplained conflicts or empty commits.
- No standalone fixup/WIP history remains.
- Commits follow dependency order and have coherent final descriptions in the
  repository's commit-message convention.
- Relevant checks pass at each intermediate commit's own revision; unavailable
  checks block completion. No broken intermediate commits remain.
- Every rebuilt commit's complete parent diff was manually reviewed when the
  commit was created. Every commit whose content or parent tree changed was
  manually reviewed again before rebuilding continued. Description-only
  rewrites have explicit evidence mappings and metadata/graph review. Every
  commit was accounted for in the final oldest-to-newest validation; no rebuilt
  slice was accepted through batch evidence alone.
