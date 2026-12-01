# Codex CLI execution

Check `codex exec --help` and `codex exec resume --help` when the installed
CLI's argument support is uncertain. Use the user's configured provider and
authentication. The Codex model ID for GPT-6.2 Sol is `gpt-6.2-sol` where the
provider offers it. Check the provider's model catalog when availability is
unclear. If the requested model is unavailable, report the blocker and proceed
with an alternative only when the user's instructions allow that choice. Use
the configured reasoning effort unless the request calls for a supported override.

## Start a run

Pass generated prompt text as UTF-8 stdin using a process argument array and
`-` as the prompt argument. This keeps paths, quotes, newlines, and shell
metacharacters literal. The examples show argument order. Supply the values in
angle brackets separately as arguments and stream in the prompt.

```text
codex exec --json -C <workspace> -m gpt-6.2-sol -s read-only -
codex exec --json -C <workspace> -m gpt-6.2-sol -s workspace-write -
```

Use the first form for queries and the second for deliveries that require
authorized workspace writes. Restrict the prompt to the requested actions,
including any permitted use of connectors. Filesystem sandbox modes alone do
not restrict connector side effects. Preserve applicable approval and sandbox
controls. If the chosen workspace is intentionally outside Git, add
`--skip-git-repo-check` when the CLI requires it. Keep the session persistent
when follow-ups are expected.

## Read the result and continue

- With `--json`, read stdout as JSON Lines and keep stderr for relevant
  diagnostics. Record `thread_id` from `thread.started`. Collect completed
  `agent_message` items and distinguish the final answer from progress messages.
  An optional `--output-last-message <path>` in a task-owned location can
  capture the final text separately. Use a fresh path if you use this flag.
- Check the process exit status and terminal turn events. A started thread,
  streamed prose, or a successful turn alone does not prove delivery. Check for
  failures and confirm artifacts as described in the skill. Reconnect messages
  can precede a completed turn. A failed or interrupted run may already have
  changed the workspace or an external system.
- Keep using the existing running handle while its turn is active. When it is
  idle, resume only the intended session from its workspace by UUID. Carry
  forward its authorized sandbox and model settings. For example, a follow-up
  to a read-only run uses the following argument order with the new prompt on
  stdin. If the installed CLI cannot enforce the needed settings on resume,
  start a new run with only the relevant evidence and the correct permissions.

  ```text
  codex exec -s read-only resume --json -m gpt-6.2-sol <session-id> -
  ```

- Distinguish a pending approval from a tool or model failure. If authorization
  or a user decision is required, relay the concrete request. Retry only when
  there is a concrete recovery, such as correcting a workspace path or
  continuing the unfinished steps after inspecting existing effects.
