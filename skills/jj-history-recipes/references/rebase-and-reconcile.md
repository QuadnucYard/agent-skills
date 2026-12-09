# Rebase and reconcile

## Normalize a moved path before rebasing

Suppose `BASE → A → B` edits `src/parser.rs` and upstream `U` moves it to
`src/syntax/parser.rs` and changes its contents. Use this preparation if the
normal rebase cannot trace the move and rewriting `A` and its descendants is
in scope. For a preservation request, port into a fresh change. To prepare
the authorized rebase, insert a temporary bridge `R` before `A` so the rename
has a parent snapshot even if `BASE` is immutable.

```sh
jj --no-pager diff --from 'A-' --to U --summary
jj --no-pager log -r 'A::'
jj --no-pager new --no-edit -B A -m 'Normalize parser path for rebase'
jj --no-pager log -r 'A-::B'
```

`R` is now `A`'s parent. Confirm that `R::B` is the entire intended subtree
in this example. Include a working-copy child if it moves with the stack. If
other descendants exist, isolate the intended work before inserting the bridge.
Record original file snapshots for comparison, then move the file independently
in each selected tree.

```sh
jj --no-pager run -r 'R::B' --root --restore-descendants -- sh -eu -c '
    test -f src/parser.rs
    test ! -e src/syntax/parser.rs
    test ! -L src/syntax/parser.rs
    mkdir -p src/syntax
    mv src/parser.rs src/syntax/parser.rs
'
jj --no-pager diff -r R --summary
jj --no-pager diff -r A --summary
jj --no-pager diff -r B --summary
```

Require `R` to contain just the mechanical move and `A` and `B` to contain
their original edits under the new path. `--restore-descendants` preserves the
other trees while each selected snapshot is transformed. A normal amendment
would replay the old-path edits against the renamed parent. If the mapping
varies by snapshot, run the transformation separately in parent-to-child
order with the same flag. For directory moves, check every source, destination,
and collision. Apply accompanying import or build-path edits where needed.

```sh
jj --no-pager rebase -s A -o U
jj --no-pager log -r 'A:: & conflicts()'
jj --no-pager diff -r A
jj --no-pager diff -r B
```

This replays local edits onto `U` without replaying `R`. Verify that upstream
edits and local behavior survive at the new path and that each milestone works.
Inspect `R::` and abandon the bridge only after checking that it has no children
or refs to keep.

## Transplant a patch after a rename conflict

Use [Inspect and recover](inspect-and-recover.md#read-a-historical-snapshot-or-patch)
to find `old_a`, the full commit ID of `A` before it was rebased. For a
single-parent change and regular text file, obtain the base and local contents
from the original path, and the upstream contents from the rebased parent.
Use an absolute `scratch` path to a temporary directory outside the repo.

```sh
jj --no-pager file show -r "${old_a}-" src/parser.rs > "$scratch/base" &&
jj --no-pager file show -r "$old_a" src/parser.rs > "$scratch/local" &&
jj --no-pager file show -r 'A-' src/syntax/parser.rs > "$scratch/upstream" &&
git merge-file -p -L upstream -L base -L local \
    "$scratch/upstream" "$scratch/base" "$scratch/local" > "$scratch/merged"
```

Inspect status and output before installing the merge. A nonzero status can
describe conflicts or an error. Incorporate both sides' edits and account for
file metadata separately. Install the reviewed result at the new path and
remove the old conflict path only after checking that upstream did not reuse
it. Edit the authorized change directly or via `jj run -r A --root` with a
deterministic script. Read the resulting patch and recheck descendants.

For structural refactoring, inspect `jj --no-pager diff -r "$old_a" --git`
and read the new files from `A-`. Map each original change to its destination
behavior. For example, port escaped-whitespace handling to the new lexer and
trailing-separator rejection to the new grammar. Resolve the obsolete path
after accounting for all changes, and test the original behavior with the
upstream APIs and consumers in place.

For a port that preserves the reviewed stack, inspect the old patch and the
chosen upstream revision directly. Apply the selected behavior in a fresh
child of that upstream revision. With a simple rename, use that revision as
the upstream input to the three-way merge. With a structural refactor, adapt
the behavior in the new files and test upstream behavior alongside it.

## Resolve the earliest conflict first

```sh
jj --no-pager log -r 'roots(conflicts() & mutable() & A::C)'
```

Check the parents of each result for an earlier conflict outside the selected
range. Resolve the earliest authorized change using a scoped merge tool or a
deterministic edit in `jj run`. Normal descendant rebasing propagates the
resolution. Recompute the conflict set and handle independently conflicting
descendants. Use `--restore-descendants` here only when the task calls for
keeping their old trees.

## Preserve manual resolutions when changing merge parents

Keep the existing resolved merge `M` and replace its parents on that change.
JJ will replay the resolution relative to the updated merged parent tree.

```sh
jj --no-pager rebase -r M -o A2 -o B2
jj --no-pager diff -r M
jj --no-pager log -r 'M:: & conflicts()'
```

Check both parent inputs, the resolution's behavior, and the new descendant
graph. A clean merge can retain a resolution that no longer fits the inputs.

## Handle redundant patches after upstream integration

Rebasing a patch onto an equivalent upstream edit can empty the patch. A
second rebase back to its original base can leave it empty. Save the original
commit ID and use `jj --no-pager duplicate A -o U` for an experiment. Recover
from the original patch if a real rebase lost work. Merge simplification and
the `merge.same-change` setting can affect this result.

If the task calls for dropping newly redundant changes, inspect the entire
affected subtree and its bookmarks before using
`jj --no-pager rebase -s A -o U --skip-emptied`. The flag removes revisions
that become empty, subject to merge and working-copy rules, and preserves
already-empty changes. Check which revisions disappeared and verify that
upstream provides their intended behavior and dependencies.

[Jujutsu conflict handling](https://docs.jj-vcs.dev/latest/conflicts/)
and [Git merge-file](https://git-scm.com/docs/git-merge-file).
