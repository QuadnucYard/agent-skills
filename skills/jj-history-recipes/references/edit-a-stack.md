# Edit a stack

## Redistribute a change while keeping its descendant's tree

Suppose `A` sets `timeout=20` while its child `B` sets `timeout=30` and adds
retry behavior. Rewrite `A`'s snapshot to set `timeout=30`, keeping `B`'s
tree fixed. `B`'s patch should then contain just the retry behavior.

```sh
old_b=$(jj --no-pager log -r B -G -T commit_id)
jj --no-pager run -r A --root --restore-descendants -- sh -eu -c '
    test "$(grep -c "^timeout=" config.ini)" -eq 1
    grep -qx "timeout=20" config.ini
    scratch=$(mktemp)
    trap "rm -f -- \"\$scratch\"" EXIT
    sed "s/^timeout=20$/timeout=30/" config.ini > "$scratch"
    cat "$scratch" > config.ini
'
jj --no-pager diff -r A
jj --no-pager diff -r B
jj --no-pager diff --from "$old_b" --to B --summary
```

If the whole file from `B` belongs in `A`, use
`jj --no-pager restore --from B --into A --restore-descendants config.ini`.
Preserved snapshots can have different patches. Verify each affected boundary
and behavior, including other children of `A` within the authorized range.

## Build intermediate commits from a correct final tree

Start with `F`, a workflow-owned change containing a correct final
implementation. Preserve its original tree while inserting each intermediate
state. The example assumes `F` is the stack tip.

```sh
old_f=$(jj --no-pager log -r F -G -T commit_id)
jj --no-pager new --no-edit -B F -m 'Introduce compatibility API'
# Record the inserted change as R.
jj --no-pager run -r R --root --restore-descendants -- /absolute/path/to/introduce-api.sh
jj --no-pager new --no-edit -B F -m 'Migrate callers to new API'
# Record the second inserted change as M.
jj --no-pager run -r M --root --restore-descendants -- /absolute/path/to/migrate-callers.sh
jj --no-pager diff --from "$old_f" --to F --summary
jj --no-pager run -r 'R::F' --ignore-changes --clean --root -- sh -c '
  CARGO_TARGET_DIR="$PWD/target" CARGO_BUILD_BUILD_DIR="$PWD/target" cargo test
'
```

`R` introduces the compatibility layer, `M` migrates consumers, and `F`
contains the remaining feature work and any planned shim removal. Inspect
each parent diff and verify each milestone on its own. An early script starts
from the parent state it inherits, so it must introduce everything its
milestone requires.

## Fold a boundary while retaining its effect

If `A` is an authorized helper whose effect belongs in its only child `B`,
save `B`'s ID and run `jj --no-pager abandon --restore-descendants A`. Review
bookmarks before abandoning `A`. Verify that `B`'s tree equals its saved tree
and that `B`'s patch and description now account for the combined change.
With multiple children, preserving their trees can duplicate `A`'s effects
across their patches. Use a single-child fold unless that duplication is
intentional.

## Copy nonadjacent patches selectively

In `BASE → A → B → C`, suppose independent fixes `A` and `C` should land on
`U`. Use `jj --no-pager duplicate A -o U`, record the copy as `X`, then use
`jj --no-pager duplicate C -o X` and record the copy as `Y`. Each copy replays
one parent-relative patch. Check both patches and run the relevant tests at
`X` and `Y`. If `C` depended on `B`, account for that dependency explicitly
before adapting or expanding the selection. Consolidate only the new copies
if a single result is desired, supplying the combined description with `-m`.

## Select shared-file hunks with a scripted diff editor

For a small, deterministic selection, provide a command-scoped diff editor.
The editor receives the original tree on the left and the editable tree on
the right. The right tree can be sparse. Check its inputs and edit only the
delivered files. In this example `settings.ini` changes `timeout=10` to `20`
and `retries=1` to `3`. Select only the timeout change into the first commit.

Save this script at an absolute path outside the repository:

```bash
#!/usr/bin/env bash
set -euo pipefail
left=$1
right=$2
grep -qx 'timeout=10' "$left/settings.ini"
grep -qx 'timeout=20' "$right/settings.ini"
grep -qx 'retries=3' "$right/settings.ini"
sed 's/^timeout=10$/timeout=20/' "$left/settings.ini" > "$right/settings.ini"
```

```sh
jj --no-pager --config 'ui.diff-editor=["bash", "/absolute/path/to/select-timeout.sh", "$left", "$right"]' \
    split -r A -i -m 'Adjust timeout' settings.ini
```

Use installed help to confirm that `-m` suppresses the description editor.
Set the residual description explicitly and verify both diffs and original-tip
tree equality. A scripted diff editor can also select changes for `squash` or
construct the desired state for `diffedit`. Use the selected subcommand's
left/right contract and supply any required messages without opening an editor.

## Choose how a deterministic transformation affects descendants

Run from the repository root or pass `--root`. Verify the set of affected
snapshots and use scripts that recognize expected inputs before they edit.

| Intent | Mode |
| --- | --- |
| Propagate a fix from a rewritten change | Default `jj run -r A` |
| Independently transform every snapshot in a range | `jj run -r 'A::C' --restore-descendants` |
| Run behavior checks without saving generated changes | `jj run -r 'A::C' --ignore-changes` |

For example, apply each snapshot's compatible generator to give every
milestone current generated files. Include all snapshots that need the
transformation. An untouched boundary can acquire a patch reversing the
transformation because its tree was preserved. Inspect generated outputs and
each affected patch, then recheck behavior. Use `--clean` when workspace reuse
could leak stale files into a run. If a command fails, inspect the exit status
and resulting graph before continuing.

[Jujutsu diff editors](https://docs.jj-vcs.dev/latest/config/#editing-diffs).
