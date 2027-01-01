# Verify and bisect

## Check trees, patches, and behavior

Choose the comparison that matches the task and use saved full commit IDs for
the original endpoints.

| Question | Check |
| --- | --- |
| Are the resulting files identical after a history-only rewrite? | `jj --no-pager diff --from "$old_tip" --to NEW_TIP --summary` |
| How has an individual patch changed relative to its own base? | `jj --no-pager interdiff --from "$old_a" --to A` |
| Does each milestone behave as intended? | Use the isolated `jj run` check below. |

Follow `cargo-cache-pool` for Rust checks. For a revision comparison, give
each checkout its own outputs even if the parent shell has a target set.
Run from the repository root in a POSIX shell.

```sh
jj --no-pager run -r 'A::C' --ignore-changes --clean --root -- sh -c '
  CARGO_TARGET_DIR="$PWD/target" CARGO_BUILD_BUILD_DIR="$PWD/target" cargo test
'
```

`interdiff` conceptually rebases the old patch onto the new parents before
comparing. Overlap or a changed representation can make the result noisy.
Compare meaningful commits individually when the rewrite must preserve their
boundaries. A matching tip can conceal broken intermediate commits. Report
behavior checks, unresolved conflicts, and skipped revisions alongside the
comparison the task requires.

## Bisect with a regression test from outside history

Use the session's clean workspace for `jj bisect run` because it edits the
working copy at each candidate. In a Git-backed JJ repository, the example below
exports tracked files from the selected commit into a disposable directory.
This keeps the injected test outside candidate history. Archived sources can
have older timestamps than cached builds. Give each revision its own Cargo
target under the session workspace's `target/` before entering the export so
a stale binary cannot decide another revision's result. Keep retained reports
outside the disposable workspace and export. Verify the harness against
known-good and known-bad endpoints and use it for a regression whose bad
result persists through the search range.

```sh
jj --no-pager bisect run --range 'KNOWN_GOOD..KNOWN_BAD' -- bash /absolute/path/to/check-regression.sh
```

`check-regression.sh` (Bash, outside the repo):

```bash
#!/usr/bin/env bash
set -u -o pipefail

workspace=$(jj root) || exit 125
export CARGO_TARGET_DIR="$workspace/target/bisect/${JJ_BISECT_TARGET:?}"
export CARGO_BUILD_BUILD_DIR="$CARGO_TARGET_DIR"
scratch=$(mktemp -d) || exit 125
trap 'rm -rf -- "$scratch"' EXIT
git archive "${JJ_BISECT_TARGET:?}" | tar -x -C "$scratch" || exit 125
cd "$scratch" || exit 125
mkdir -p tests || exit 125
cp /absolute/path/to/regression.rs tests/target_regression.rs || exit 125
cargo test --test target_regression --no-run || exit 125
cargo test --test target_regression
```

In the ordinary search, exit `0` marks good, `125` skips an untestable
candidate, `127` aborts, and other nonzero statuses mark bad. Make setup
failures and unrelated test failures distinguishable from the target
regression. The example assumes a dedicated integration test and that
compilation failure makes a revision untestable. Pick an unused test path.
`git archive` omits submodule contents and Git metadata. Use an isolated
checkout or a suitable exporter when the test needs those inputs. Report
remaining candidate ambiguity if the skipped revisions prevent a unique result.
