---
name: jj-history-recipes
description: >
  Solve specific Jujutsu history problems such as rebasing across upstream
  renames, preserving descendant snapshots while editing a stack, selecting
  mixed-file hunks, recovering a lost patch, reconciling divergence or a stale
  workspace, comparing rewrites, and bisecting with a new regression test.
license: MIT
---

# Jujutsu History Recipes

Load the reference for the operation at hand. Follow any existing workflow's
scope, source-preservation rules, and validation requirements when applying a
recipe inside it.

| Situation | Reference |
| --- | --- |
| Upstream moved or split a file, a rebase conflict propagated, merge parents changed, or upstream absorbed local changes | [Rebase and reconcile](references/rebase-and-reconcile.md) |
| Move work between commits, build intermediate states, fold a boundary, copy selected patches, select hunks by script, or transform multiple snapshots | [Edit a stack](references/edit-a-stack.md) |
| Inspect an old revision, restore a lost patch, reconcile already-divergent rewrites, or update a stale checkout | [Inspect and recover](references/inspect-and-recover.md) |
| Compare trees or patches, test intermediate changes, or bisect with an external regression test | [Verify and bisect](references/verify-and-bisect.md) |

Use the owning specialist when the requested outcome is a semantic split
(`jj-split`), a planned restack (`jj-plan-restack` and `jj-execute-restack`),
additive patching (`jj-patch-stack`), or damaged repository metadata
(`jj-repair-state`). These recipes can support those workflows where their
contracts allow the operation. For review-only work, use read-only inspection.
When the source must stay intact, use its historical patches as evidence and
make the port or repair in a fresh change on the intended destination. Follow
`jj-patch-stack` if the deliverable is an additive patch graph on existing
targets.

## Prepare the operation

- Reuse the workspace assigned to this agent session while work is active.
  Select revisions explicitly wherever the working copy points.
  Reserve additional workspaces for parallel work. Get explicit approval
  before affecting a workspace outside this session.
- Identify the exact revisions and repository with `jj root`. Before a
  rewrite, inspect working-copy changes, the actual rewrite range, refs, and
  registered workspace heads. Snapshot in the authorized workspace, record the
  latest operation ID with `jj --no-pager op log -G -n 1 -T 'id ++ "\n"'`,
  and save full commit IDs for old trees or patches. Keep the workflow's safety
  tag or other required source pin when reconstruction must preserve the source.
- Work on authorized mutable revisions. Check affected descendants and their
  workspace heads even when targeting just one revision. Serialize repository
  mutations and inspect conflicts and divergence after each mutation. Follow
  the owning workflow's stop and recovery rules for unexpected divergence.
- Examples use POSIX shell syntax unless marked Bash. Replace uppercase
  revision labels with change IDs, bookmarks, or explicit revsets. Shell
  variables named `old_*` contain saved full commit IDs. Examples assume a
  linear, single-parent stack unless they describe a merge. Check `jj --version`
  and the installed subcommand's `--help` for recent flags. Keep temporary
  scripts and extracted files outside the repository.

For branches you develop, advance one local bookmark per branch to its latest
verified tip. Preserve protected refs and keep read-only operations read-only.
When the entire task is complete, verify the bookmarks, retained files, and a
clean working copy before removing the session's disposable workspaces. Keep
the main checkout intact.

See the [Jujutsu CLI reference](https://docs.jj-vcs.dev/latest/cli-reference/)
and [revset reference](https://docs.jj-vcs.dev/latest/revsets/).
