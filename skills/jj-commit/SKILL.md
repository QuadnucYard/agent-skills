---
name: jj-commit
description: Write Jujutsu (jj) descriptions for merge-ready changes, development checkpoints, and experiments. Use for starting or finishing jj tasks, drafting messages, and rewriting stale or concatenated descriptions.
license: MIT
---

# JJ Commit

Write a concise Conventional Commit subject and a meaningful body grounded in
the actual change. Keep describing an existing change separate from finishing
the working-copy change. A request for a message alone authorizes drafting;
a request to redescribe a change authorizes applying its replacement description,
without committing or advancing the working copy.

## Red line: serialize description updates

Never update descriptions concurrently in the same repository, even for
different changes or from separate workspaces. Description rewrites can also
rewrite descendants; overlapping updates can create divergent changes. Use
one writer and await each description-changing command, including `jj describe`
and `jj commit`, before starting the next. Parallel inspection and drafting
are fine, but agents must hand drafts to the single writer. Before each write,
refresh the target's current commit ID and full description; if either changed
since inspection, reconcile the draft before applying it.

Check which other workspace heads would move before rewriting a change. Obtain
explicit user approval before affecting a workspace outside this session.

## Red line: stop on unexpected divergence

After each repository mutation, check for newly divergent changes. If unexpected
divergence appears after an operation, stop further mutations immediately.
Report the operation and affected changes, inspect the operation log and
divergent versions without changing them, and ask for the user's approval to
undo the offending operation. Do not automatically abandon a version, resolve
the divergence, or continue the task.

Only after explicit approval, undo the identified operation, taking care not to
revert unrelated or concurrent work. Verify that the prior state is restored
and the unexpected divergence is gone before proceeding with the task. If a
safe undo is unclear or divergence remains, stop and report the blocker.

## Choose the description by purpose

Use the intended destination of the individual change. Follow the user's
stated intent or the established workflow. Use the merge-ready form for
ordinary completed work intended to land. A stack can contain changes with
different purposes, and `jj commit` alone does not make a change merge-ready.

- **Ready to merge.** Explain the delivered behavior, why it matters, and
  consequential design decisions or constraints. Keep relevant evidence, such
  as a measured effect that justifies the design. Omit working plans, progress
  diaries, resolved blockers, amendment or fold instructions, and routine
  verification output. Report current verification separately.
- **Quick development to amend later.** Make the provisional status clear.
  Quick development usually follows a step-by-step plan. Reference the plan
  when it is available and identify the step or milestone this change covers.
  Capture progress, verified behavior, findings, deviations from the plan,
  open blockers, and the next step. If the plan is unavailable to the reader,
  give enough context to resume. Record the intended disposition when known.
  Use a stable jj change ID for a known dependency or fold target.
- **Exploration.** Start from the goal or question. Exploration usually leaves
  the method open. Record the approach actually tried and measured results such
  as runtime or compilation time. For a comparison, identify the exact baseline
  and candidate revisions or artifacts, and give the values, units, and change
  observed under comparable conditions. Include the command or setup needed to
  interpret the figures. Record negative or inconclusive findings and unavailable
  measurements honestly. Say what the evidence supports and where to find
  retained detailed output when it exists.

When preparing a provisional or exploratory change to land, rewrite its
description around the delivered result. Carry forward findings and measurements
that still explain or support the result. Preserve other useful context in the
source history or an existing report when available.

## Message conventions

- Use `type(scope): subject`; omit the scope when it adds no useful context.
  Choose the type by intent, such as `feat`, `fix`, `refactor`, or `docs`.
  Use an imperative subject, no trailing period, and aim for at most 72 columns.
- Always include a body, separated from the subject by a blank line. Explain
  the motivation and follow the guidance for the change's purpose. Avoid
  repeating the subject in longer words.
- Describe important design decisions, constraints, or tradeoffs when they
  explain the approach. Omit implementation inventories, helper names, file
  lists, and step-by-step mechanics unless they express an important technique
  or design decision the reader needs to understand.
- Use literal inline backticks for identifiers, commands, flags, paths, and
  code values when mentioned. Do not wrap ordinary prose in backticks. If a
  code span contains a backtick, use a longer backtick delimiter.
- Hard-wrap body prose at 72 columns, including bullet indentation. Break at
  word boundaries; keep code spans and URLs intact even if they exceed the
  limit. Preserve blank lines between paragraphs and before footers.
- Mark incompatible changes with `!` and a `BREAKING CHANGE:` footer that
  explains the impact and required migration. Add issue references only when
  known and relevant.

Example:

```text
fix(cache): isolate entries by workspace

Shared cache entries could leak settings between workspaces. Scope cache
identity to the workspace so each project retains its own configuration.

Keep `--no-cache` as an explicit bypass for troubleshooting.
```

## Describe or redescribe

For a describe or redescribe request, read
[references/redescribe.md](references/redescribe.md). Compare the existing
description against the target's current contents, consolidate squashed messages,
remove stale claims, and fully rewrite poor descriptions. Apply only the
description; do not finish or advance the working-copy change.

## Task and commit workflow

1. Reuse the workspace assigned to this agent session while work is active.
   The user will leave this workspace alone. Only parallel work
   needs additional workspaces. Before new edits, use `jj --no-pager status`
   and `jj --no-pager diff --git` to check for an empty diff, conflicts, and
   unexpected untracked files. A described empty change is clean. If the
   base changes, use `jj new <base>` in the same workspace. For existing
   edits, drafts, or description-only requests, keep the current checkout
   and target the requested change directly.
2. Determine the change's purpose. Prefer setting a provisional description
   before editing to name the scope and motivation. For quick development,
   identify the plan step when one exists. For exploration, state the goal.
   Inspect existing edits first when continuing a task.
3. Review the target's full `jj --no-pager diff -r <target> --git`, status,
   and nearby `jj --no-pager log`. Reconcile the description with the actual
   result and intended destination; use the redescribe reference when replacing
   existing text.
   Commit only agreed work with jj, never `git add` or `git commit`. Do not
   reorganize history merely to write a message.
4. Run required tests and applicable checks against the exact content to commit;
   rerun affected checks after edits. Failed or skipped required tests and
   unavailable tooling block a merge-ready commit. An in-scope local
   checkpoint or experiment may record incomplete verification if repository
   rules allow the commit. Record what was checked, what is pending or blocked,
   and why. If no tests apply, say so and run applicable verification. Message
   drafting may proceed without claiming verification.
5. Finish verified work where it was done, including in `default`. To commit
   the whole working-copy change, apply the complete final description to
   `@` using the stdin workflow below. After it succeeds, read back the
   description and confirm the working copy still contains the verified change
   and no new divergence appeared. Run `jj --no-pager new` to start an empty
   child. A description-only request ends after applying and verifying the
   description on its target.
6. Read back the saved description, checking the revision, backticks, and
   newlines. Before handing off file-changing work, verify a clean working copy
   with `jj status` and `jj diff`. Check for conflicts and unexpected untracked
   files. Preserve and report any unrelated edits. Report the change ID and
   verification separately. Skip empty completion commits.
7. For each branch you develop, mark the verified commit with a local jj
   bookmark. Advance the same bookmark as the branch grows. Never mark the
   empty child or move unrelated refs. Once all work is complete, verify the
   bookmark and retained files. Release any `cargo-cache-pool` ticket before
   removing the session's disposable workspaces. Keep the main checkout
   and unrelated workspaces. Report the bookmark and cleanup outcome.

Follow repository rules for retaining results and reports. Never track them
without explicit user approval. Use the main workspace's designated durable
untracked directory for local records. Keep valuable files out of agent
checkouts, `/tmp`, `target/`, and other disposable paths.

## Apply a description from stdin

Run `jj --no-pager describe --stdin -r CHANGE_ID` under the runner's normal
repository permissions. Replace `CHANGE_ID` with the resolved target, or use
`@` for the working-copy change. Pass the complete subject and body through
the runner's stdin input if available. Otherwise, use the shell's literal
multiline syntax. Run `jj` directly in the selected shell.

In POSIX shells, quote the opening delimiter and choose one that does not
occur on a line by itself in the message.

```sh
jj --no-pager describe --stdin -r CHANGE_ID <<'JJ_DESCRIPTION'
fix(cache): preserve cached settings

Keep `--no-cache` available for troubleshooting.
JJ_DESCRIPTION
```

In PowerShell 7+, use a single-quoted here-string with its default UTF-8
native pipeline encoding. Use another input method if a message line begins
with the closing marker `'@`. Windows PowerShell 5.1 can add a byte-order
mark to this pipe. Use the runner's stdin input or the file redirect below
in Command Prompt when PowerShell 7 is unavailable.

```powershell
$description = @'
fix(cache): preserve cached settings

Keep `--no-cache` available for troubleshooting.
'@
$description | jj --no-pager describe --stdin -r CHANGE_ID
```

In Windows Command Prompt, use file redirection if the runner already
provides a writable temporary location outside the working copy. Save the
message there as literal UTF-8 without a BOM.

```bat
jj --no-pager describe --stdin -r CHANGE_ID < "C:\path\to\commit-message.txt"
```

Check the exit status and read back the full saved description with
`jj --no-pager log --no-graph -r CHANGE_ID -T description` before continuing.
Verify the backticks, paragraph breaks, and non-ASCII text as applicable.

For a one-step or path-selective `jj commit`, a runner with a shell-free
argument array can pass the complete message as one `-m` argument. Keep
the message text out of shell command strings and avoid interactive editors.

For signing failures, use only a repository-documented solution within existing
authorization. Otherwise stop, report the issue, and provide the full proposed
message in a code block. Do not repair or disable signing or invent a workaround.
