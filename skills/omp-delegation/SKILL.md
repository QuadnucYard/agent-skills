---
name: omp-delegation
description: Delegate delivery work or read-only questions to Oh My Pi (`omp`), or follow up on an OMP session, when the user asks to use OMP. Resolve the model choice before dispatch and verify the result.
license: MIT
---

# OMP Delegation

## Resolve the model before dispatch

- Use the model the user specifies. Prefer the exact OMP `provider/modelId`
  selector and preserve any requested thinking or speed suffix. If a name is
  ambiguous, check `omp models find <name> --json` and ask the user to choose
  among the matches. If their choice is unavailable, report it and ask what to
  use. Never substitute another model on your own.
- If the user leaves the model unspecified, first look up OMP's configured
  default for the intended working directory and profile. Name the result, ask
  why they didn't specify a model, and ask whether to use that default or a
  different model. For example, “OMP's configured default here is `<model>`.
  Why did you leave the model unspecified? Should I use that default or another
  model?” Wait for a model choice or confirmation before sending the task. If the
  user explicitly requests the configured default, resolve it and use it.
- If the default is absent, ambiguous, or inaccessible, say what you found and
  ask why the model was omitted and which model to use. Never treat the first
  catalog entry, OMP's automatic fallback, or a different profile's default as
  the user's choice.

Run `omp config get modelRoles --json` from the target directory with the same
profile and configuration overlays intended for the run. Read `value.default`
and follow any configured `@role` references in the same record. If a selector
is a list, resolve its candidates in OMP's configured order using the available
chat catalog. If the run explicitly uses a named preset, inspect its entry in
`omp config get modelPresets --json` for the preset's effective default role.
Treat unresolved aliases, conflicting selection rules, and unverified catalog
matches as unresolved defaults. Use metadata lookups here so no task prompt is
sent during discovery. See [OMP model resolution](https://upd.dev/can1357/oh-my-pi/src/branch/main/docs/models.md).

## Send the task

Give OMP the objective, workspace, relevant inputs, allowed actions, and
observable completion criteria. Tell it to work directly and return artifact
paths or evidence, checks performed, and unresolved issues. For a question,
request evidence and limit tools to the read-only capabilities required. For
delivery, carry forward the user's authorization for edits and any separately
authorized commit, publication, or external action. Share only relevant inputs.

Use `omp --help` to verify flags on the installed version. Run from the target
directory or pass `--cwd`. Use `--print` for non-interactive execution. Pass the
exact approved model with `--model`; omitting it can let OMP choose an available
substitute. Preserve the applicable authorization and isolation. For example,
`--no-tools --tools read,grep,glob` limits a local source question to those
built-in tools. Keep the delegated process within the filesystem and network
scope authorized for the task.

For model pinning, disable automatic model switches using the installed version's
supported run flags and a temporary `--config` overlay. On current versions,
use `--no-prewalk` and the following overlay, leaving saved settings alone.

```yaml
retry:
  modelFallback: false
contextPromotion:
  enabled: false
```

Generate a lowercase UUID if the run may need follow-up and pass it with
`--session-id`. Save the ID, workspace, profile, model, and running handle. Pass
the prompt as a single literal argument, or use an `@file` argument for a long
prompt. For example, after replacing the placeholders and creating the overlay:

```sh
omp --cwd '<workspace>' --print --model '<provider/modelId>' --no-prewalk --config '<overlay.yml>' --session-id '<uuid>' '<task prompt>'
```

## Follow up and verify

For status, check the exact run's process, session, or artifacts first. To send a
follow-up, use `--resume <exact-session-id-or-path>` in the original workspace
and profile. Keep its confirmed model unless the user requests a change. If the
prior model cannot be verified or used, resolve the model with the user before
sending more work. Use a fresh session only when the task can proceed with the
available context and earlier side effects have been checked.

Follow the run through completion. Verify artifacts or diffs and check whether
the original acceptance criteria were met. For questions, validate the material
claims against their sources. If OMP reports failure or the work is incomplete,
inspect partial effects before retrying and send only the remaining work. Report
the outcome, verification, and any blocker in the user's language.
