---
name: jj-development-workflow
description: >
  Run quick, append-only development or review and targeted fixes in a Jujutsu
  workspace. Use when starting or resuming a jj development stack, applying
  review fixes, or managing a session's workspace and retained results.
license: MIT
---

# JJ Development Workflow

Use **quick development** to build and document a stack incrementally. Use
**review and fix** to investigate an existing revision or stack and apply
authorized repairs. Both modes preserve completed changes and share the
session's `jj workspace`. A review-only request ends with findings.
Restacking, folding patches, and publishing have their own scope.

After a rebuild replaces a stack, use the rebuilt tip for follow-up development
and verified fix commits. The superseded source is read-only history. Keep the
rebuilt commits intact and rebuild again only when the task requires a change to
the history itself.

## Reuse one workspace while work is active

In each repository, reuse the workspace assigned to or created by this
session for serial tasks and follow-ups until the work is complete.
The user will not edit your session workspace. You can move its working copy
without reconfirming ownership. Reserve additional workspaces for parallel
tasks that need independent working copies.

1. Identify the repository with `jj root`. Check for a pre-created session
   workspace with `jj --ignore-working-copy --no-pager workspace list`.
   Record its name and path for reuse and cleanup. A clean checkout or a
   matching revision does not establish ownership.
2. If work requires a checkout and the session has none, create one. This
   also covers replacing a deleted checkout. Resolve the base as described
   below and follow repository naming and path conventions. Never put a jj
   workspace under `target/` or another build or cache directory. Run from
   a clean, authorized checkout.
   The command can snapshot the source, so disclose pending edits and get
   approval before affecting a workspace outside the session.

   ```sh
   jj workspace add --name <name> -r <base-commit-id> <path>
   ```

   Use `--no-colocate` when Git worktree integration is unnecessary.
3. Before rewriting a revision, compare it and its descendants with registered
   workspace heads. Use `--ignore-working-copy` for inspection elsewhere.
   Get explicit user approval before affecting a workspace outside this
   session, including indirectly through a rewrite. Name it and explain the
   effect.

## Choose the revision for each task

Resolve and record the base change ID and commit ID with
`jj --ignore-working-copy --no-pager log`. Use the agreed integration base
for independent work, the completed stack tip for a continuation, or the
exact reviewed revision for a check. For stacked fixes, choose the reviewed
tip that contains the dependencies the fixes need.

Inspect `jj --no-pager status` and `jj --no-pager diff --summary` in the
session workspace. Resume your own in-progress work directly. For new work,
preserve pending edits, account for ignored files, and start with an empty,
conflict-free change. Commit unfinished work only when a checkpoint is in
scope and describe its status.

If the working copy has the wrong parent, use `jj new <base-commit-id>` in
the same workspace and verify the parent before editing. For example, after
working on a feature, use `jj new 'trunk()'` for an independent fix on trunk.
Return to the feature with `jj new <feature-bookmark>` for the next increment,
including in a fresh workspace after cleanup. Verify the bookmark against
the recorded tip first.

## Keep valuable files out of disposable paths

Follow repository rules to decide whether and where to save results, reports,
benchmark data, plans, and other records. Before producing anything to keep,
choose a durable path outside agent checkouts, `/tmp`, `target/`, and other
disposable directories. Never track these files without explicit user approval.
An ignored directory can still be disposable.

Resolve the main root with `jj workspace root --name <main-name>`. Use its
designated untracked directory for local records, such as `<main-root>/work/`
when the repository uses `work/`. The same relative path in the agent checkout
will disappear. If required records have no safe destination, report the gap
before risking their loss.

## Keep Cargo caches disposable

When sharing Rust builds, set `CARGO_TARGET_DIR` to the absolute path of the
main checkout's Cargo target directory. If the cache is stale, check which
target Cargo will clean. Try clearing only this workspace's build artifacts
first when that is simple and safe. If you cannot isolate them, switch to a
private target. Never run an unscoped `cargo clean` against the shared target.

For an isolated rebuild, explicitly point `CARGO_TARGET_DIR` at the absolute
`<agent-workspace>/target/` path. Never put a private cache in a sibling
directory, `/tmp`, or any other external location. Removing the workspace
must remove its private cache too.

## Quick development

- Append a coherent change for each increment or meaningful checkpoint. Use
  a new change for follow-ups, including corrections to your earlier commits.
  Preserve all finished commits and descriptions. Keep amendments, rebases,
  squashes, absorbs, and abandonment of completed revisions outside this mode.
  Moving to a newer integration base or cleaning up history is a separate task.
- Choose each description by intended use. Follow the message guidance in
  `jj-commit` when available.
  - **Land independently.** Explain the delivered behavior, motivation, and
    consequential design decisions. Keep progress, blockers, integration
    instructions, and routine checks in the handoff.
  - **Amend, fold, or replace later.** Reference the step-by-step plan when
    available and identify the step covered. Record progress and verification
    so far, findings, deviations, blockers, and the next step. State the
    intended disposition, including a named decision when integration is
    pending. Use stable jj change IDs for dependencies and fold targets. If a
    later checkpoint changes the disposition or resolves a blocker, record the
    update there.
  - **Explore.** Start from the goal or question and choose how to investigate
    when the method is open. Record the approach actually tried and the results.
    For runtime, compile time, or other comparisons, identify the exact baseline
    and candidate revisions, the conditions, values, units, and observed change.
    Note inconclusive or unavailable measurements and point to retained outputs
    when available.

## Review and fix

- Review the specified revision or range directly. For checks that need
  files, use the exact reviewed tree in the session workspace or a temporary
  export. Preserve working-copy state during read-only review.
  Check design adoption, behavior, regressions, and dependencies. Tie each
  finding to the responsible change and affected behavior. Skip formatting
  and linter checks during review.
- For each authorized fix, append a narrowly scoped change on a base that
  reproduces the issue and contains the needed dependencies. Group findings
  only when the same correction resolves them. Keep unrelated repairs in
  their own changes and leave reviewed revisions intact.
- Verify the behavior that exposed the defect against the repaired tree.
  Explain the defect and what makes the fix sufficient. For a fix intended to
  fold, also record the affected change ID, fold target, and any dependencies
  that constrain where it can land.

## Finish each change

For agent-made changes, record agent identity in the commit message only for
quick development checkpoints and exploration.

1. Inspect the task diff and verify the relevant behavior. `jj fix` is
   allowed on your own in-progress change. Scope it explicitly with
   `jj fix -s @ <paths>` after checking that `jj log -r '@+'` is empty.
   The command can affect descendants, and the default source can include
   other mutable revisions. Keep the configured tool's in-scope edits and
   review them with the task diff. Avoid spending time reverting acceptable
   formatter churn line by line. Recheck affected behavior after it runs.
2. Commit the current change with `jj commit -m <complete-description>`
   using literal multiline text. Serialize mutations to shared repository
   state, even across workspaces. Review the saved description and completed
   diff. Verify a clean working copy before handoff with `jj --no-pager status`
   and `jj --no-pager diff --summary`. Check for conflicts and unexpected
   untracked files. Preserve and report any unrelated edits.

## Handoff and cleanup

Keep one local jj bookmark per branch you develop. At the first verified
commit, use `jj bookmark create <name> -r <tip>` with an unused name unless
the branch already has a designated bookmark. As the branch grows, advance
that same bookmark with `jj bookmark move <name> --to <tip>`. Use the latest
verified commit, never the empty working-copy child. Do not create a bookmark
per increment. Preserve unrelated refs and safety tags. A read-only review
needs no bookmark.

Remove each parallel workspace when its work ends. Once the entire task is
complete, remove the session's own disposable workspace too, including one
pre-created for this agent. Keep the main checkout and other users' or
agents' workspaces intact.

1. Stop tools using the checkout. Account for tracked, untracked, and ignored
   files. Finish all intended commits and preserve any remaining valuable
   files. Verify the working copy is clean and each branch bookmark resolves
   to its recorded tip in the shared repository. If anything is at risk,
   keep the workspace and report the blocker.
2. From a clean checkout you are keeping, verify the registered name and
   resolved absolute path of the workspace to remove. Run
   `jj workspace remove <name>` to unregister it and delete its directory,
   including ignored and untracked files.
3. Verify the registration and directory are gone and the bookmarks still
   resolve to the recorded tips. Report the base and completed change IDs,
   branch bookmarks, retained artifact locations, and cleanup outcome.
