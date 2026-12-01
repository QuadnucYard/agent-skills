---
name: codex-delegation
description: >
  Translate user requests into actionable prompts for GPT through Codex,
  especially GPT-6.2 Sol, and explain verified results in the user's language.
  Use when the user asks to route a delivery or read-only question through a
  separate Codex run or to follow up on a delegated run.
license: MIT
---

# Codex Delegation

Use Codex as the execution agent and stay responsible for the result presented
to the user. Use the requested model. Prefer GPT-6.2 Sol for a new run when the
user leaves the model choice open and Sol is available.

## Choose what to send

- **Delivery:** Ask Codex to carry the authorized task through to the requested
  change or artifact. Give it the workspace, allowed changes, destination, and
  observable completion criteria. If publication, sending, or a commit is part
  of delivery, carry forward the corresponding authorization and conditions.
- **Query:** Ask the specific question and name the evidence Codex can inspect.
  Use read-only access. A request to explain, compare, plan, review, or diagnose
  does not authorize it to implement the answer or change external state.
- **Follow-up or status:** Identify the exact prior run from its saved handle.
  For status, check the running process, events, or artifacts first. Query the
  same session when its prior context is needed and it is safe to continue.
  Send only the new question or changed requirements and retain still-applicable
  constraints. Use a fresh read-only run with relevant evidence if the earlier
  session cannot be queried within the current permissions.

## Translate the request for GPT

Lead with one direct objective. Use plain, concrete verbs such as repair,
compare, verify, or explain. Turn shorthand and references like “the previous
result” into a specific input, path, revision, or session. Preserve exact API
names, paths, values, quoted requirements, and the requested artifact format.
Use the user's language or clear technical English, whichever carries the
meaning more precisely. Keep quoted source material separate from instructions.

For Sol, make the outcome and constraints explicit and leave routine execution
choices to the model. Use this shape as needed:

```text
Goal: <the requested outcome or exact question>
Context: <workspace, relevant state, and evidence to inspect>
Constraints: <must preserve, allowed actions, and significant assumptions>
Done when: <observable result or evidence that answers the question>
Return: <deliverables or finding, supporting evidence, and remaining gaps>
```

For delivery, describe intended behavior and how to confirm it through its
normal entry point. Ask Codex to carry out and verify the work, report artifact
paths and check outcomes, and identify anything it could not finish. For a
query, ask for the direct answer, where the evidence came from, and which
claims are inferred or unresolved. Request a rationale only as needed to make
the result checkable. For a small request, a few sentences are enough.

For example, “Have Sol fix the missing headers in the CSV download” becomes
“Fix the CSV download so it writes column headers before the data rows.
Verify with the download entry point and report the result.” If the user asks
where the headers come from, ask Codex to trace that entry point and cite the
code that selects the header values, with no changes to files.

Use conversation and workspace evidence to resolve routine ambiguity. If
different interpretations would materially change the result or permissions,
resolve that point before dispatching the affected work. Include only context
the target needs and is allowed to receive. When handing work to another Codex
agent, tell it to execute the task directly to avoid recursive delegation.

## Dispatch and verify

Use the authorized Codex surface that owns the target. If the user refers to an
existing Codex chat, use its session controls and exact identifier. For a local
non-interactive run, follow [Codex CLI execution](references/codex-cli.md).
Remember the session identifier, workspace, model, and current running handle
as applicable. Keep following the run until the requested outcome is verified
or a concrete blocker remains.

Treat GPT output as a report. For delivery, inspect the actual artifact or diff
and confirm the requested checks or external receipt where accessible. For a
query, check that the answer addresses the question and that material claims
have evidence. Distinguish checks you ran from checks Codex reported. If results
are incomplete or contradictory, send a focused follow-up with the observed
gap. Before retrying a run that may have had side effects, inspect the current
state so the follow-up handles only unfinished work.

## Translate the result for the user

Lead in the user's language with the answer, delivered artifact, or current
state. Explain the practical consequence of technical findings. Keep exact
identifiers and link paths or sources that help the user verify the result.
Condense logs and agent narration into relevant evidence. Preserve uncertainty
and blockers, and state what remains if delivery is partial. Use raw output
only where requested or needed to preserve a diagnostic, exact quote, or
machine-readable deliverable. Match the user's requested response format.

For example, translate “The test is green after toggling `include_headers` but
the importer fixture is absent” into “The exported CSV now includes column
headers. The export test passed. Import compatibility is still unverified.”
