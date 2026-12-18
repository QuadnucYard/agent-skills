---
name: explain-changes
description: Explain uncommitted changes, a diff, a pull request, or one or more commits. Use when a reader asks what changed, what problem it solves, or how the solution works.
license: MIT
---

# Explain Changes

Lead with the situation that made the change useful. Give the reader enough
context to understand the solution without opening the diff. Keep an
explanation request read-only and leave out review verdicts unless requested.

## Find the problem and solution

Read the diff against the requested baseline. Use relevant callers, tests,
or examples to check what happened before and what happens now. Treat commit
messages as clues to intent. If the reason is uncertain, distinguish the
observed effect from any inferred motivation.

- **Problem.** Who encountered the limitation, under what conditions, and
  with what consequence? For a feature, describe the unmet need. For a
  refactor, describe the maintenance constraint. Avoid inventing a bug.
- **Solution.** Explain the key decision and why it addresses that specific
  limitation. Replace vague claims like “improves reliability” with the rule
  that makes the outcome different.
- **Effect.** Show the same situation after the change. Mention any material
  tradeoff, remaining limitation, or behavior that deliberately stays the same.

A short paragraph often covers all three.

> If you typed “cats” while the search for “cat” was still running, the older
> results could arrive last and replace the ones you wanted. Now only the
> latest search can update the list, so you still see results for “cats”
> even if the search for “cat” finishes later.

## Choose the right level of detail

Skip file lists, helper names, and line-by-line edits by default. Include
structure when omitting it would hide why the solution works or what the
change achieves. For example, explain which responsibility moved, who owns
it now, and what that makes possible.

> The CSV and JSON importers each defined their own duplicate rules, so a
> policy change required two edits. Both now send records through one shared
> check. The same records count as duplicates, but maintainers can update the
> rule in one place.

When the reader asks for implementation detail, trace the relevant example
through the code at the requested depth. Tie each step back to the problem.

## Explain several commits together

Group related commits by the problem they solve. Explain their combined
effect, giving independent changes their own explanations. Check the end of
the requested range for later corrections or reversals. Use commit order
when a dependency, reversal, or explicit request makes the sequence important.
For a commit-by-commit walkthrough, show how each step contributes to or
revises the overall solution.
