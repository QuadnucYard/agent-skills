# Inspect and recover

## Read a historical snapshot or patch

Use `evolog` to find an earlier version of a change by its full commit ID.
Use the operation log when you need the complete view from before a rewrite.

```sh
jj --no-pager --ignore-working-copy evolog -r A
jj --no-pager --at-op OLD_OPERATION log -r A
# Set old_a to the full commit ID from before the rewrite.
jj --no-pager --ignore-working-copy diff -r "$old_a" --git
jj --no-pager --ignore-working-copy file show -r "$old_a" src/lib.rs
jj --no-pager --ignore-working-copy interdiff --from "$old_a" --to A
```

Read the original patch before inferring intent from current conflict markers.
A single old guard can produce a conflict spanning a rewritten function. Port
the guard's behavior to the new function. For an inspection or comparison,
use the historical ID directly. `jj new` or `jj edit` can make hidden versions
visible and introduce divergence. To execute a check on the old tree, use
`jj run --ignore-changes` if the installed version accepts that revision.

## Recover a lost patch while keeping later work

Find the pre-rewrite patch and compare it with the current destination.
Prefer reapplying the missing deltas over restoring a past repository
operation. Later operations may contain unrelated valid work. For a
destination whose history must stay intact, apply the recovery to a fresh
child. The scratch-and-squash example below assumes `CURRENT` is an authorized
mutable change.

For a single-parent `CURRENT`, create a scratch copy of the old patch on the
current parent and record its change ID as `D`:

```sh
jj --no-pager duplicate "$old_a" -o 'CURRENT-'
jj --no-pager diff -r D
jj --no-pager interdiff --from D --to CURRENT
```

Only if `D`'s patch at `src/log.rs` is exactly the missing fix and applies
without displacing current work, move it with:

```sh
jj --no-pager squash --from D --into CURRENT src/log.rs -m 'Complete destination description'
```

For mixed edits, adapt the missing hunks manually or use a
[scripted diff editor](edit-a-stack.md#select-shared-file-hunks-with-a-scripted-diff-editor).
Copy a whole historical file only if all its current work is accounted for.
Verify intended behavior and retained later edits. If `D` remains, review its
diff, children, and refs before abandoning it.

## Reconcile divergent rewrites of a single change

Use for a requested repair of existing divergence. When divergence arises
unexpectedly during another workflow, stop mutations and follow that workflow's
recovery rules. Inspect both full commit IDs, the common predecessor, and
affected descendants, workspaces, and bookmarks.

```sh
jj --no-pager --ignore-working-copy log -r 'divergent()'
jj --no-pager --ignore-working-copy evolog -r "$a1"
jj --no-pager --ignore-working-copy evolog -r "$a2"
jj --no-pager --ignore-working-copy interdiff --from "$a1" --to "$a2"
```

If reconciliation is authorized and the installed version supports it, select
only the versions in scope.

```sh
jj --no-pager converge --no-interactive -r "$a1 | $a2"
```

The command can decline without modifying history. Check the
resulting operation, graph, descendants, refs, and remaining divergence. If
the heuristic declines or yields conflicts, use the predecessor and both
patches to construct the intended result. Confirm all intended changes from
both sides before discarding a redundant version.

## Update a stale workspace

For an ordinary stale workspace, preserve important unsnapshotted files
externally if their state is uncertain. Run from the affected authorized
checkout.

```sh
jj --no-pager workspace update-stale
jj --no-pager status
jj --no-pager diff
jj --no-pager log -r '@ | @- | (mutable() & conflicts())'
```

Review preservation of local edits and any new recovery changes or conflicts
before continuing. Let the workspace reconcile against shared history. Missing
objects or corrupt operation state require the `jj-repair-state` workflow.

[Jujutsu divergent changes](https://docs.jj-vcs.dev/latest/guides/divergence/).
