---
name: cargo-cache-pool
description: >
  Choose safe Cargo output directories for Rust builds, tests and checks in
  jj workspaces. Reuse compiled dependencies, release an agent's slot or
  recover an orphan. Use when switching checkouts or diagnosing stale builds.
license: MIT
---

# Cargo cache pool

Compare `jj --ignore-working-copy workspace root` with the result using
`--name <main-name>`. An idle checkout or an identical revision does not
make main's target safe to borrow. Cargo can mistake older files in another
checkout for unchanged inputs.

- **In main**, use its normal Cargo configuration for ordinary builds.
- **In another jj workspace**, keep one exclusive ticket across commands
  from the same Cargo workspace root. Parallel workspaces need separate slots.
- **For clean checks, stale results, archives, bisects or controlled comparisons**,
  use a fresh private directory per candidate, even in main. Also use private
  outputs when the pool is full, unavailable or incompatible. Set both
  `CARGO_TARGET_DIR` and `CARGO_BUILD_BUILD_DIR` to the same absolute path
  under this checkout's `target/`. Check command and wrapper overrides.

## Use a ticket

Run [cargo_pool.py](scripts/cargo_pool.py) with Python 3.11+, jj with recorded
roots and Cargo. Run from the Cargo workspace root. If main's jj name differs
from `default`, put `--main NAME` before each subcommand. The helper manages
`<main>/.cache/cargo-pool/` on writable local disk. Reserve it for the pool.
Agree on a slot limit per repository. The default is three, created on demand.

```sh
python /path/to/cargo_pool.py reap
python /path/to/cargo_pool.py claim
# Substitute the printed ticket for TICKET. Pass arguments after "cargo".
python /path/to/cargo_pool.py run TICKET check --workspace
python /path/to/cargo_pool.py run TICKET test -p my_crate
python /path/to/cargo_pool.py release TICKET
```

Claim once, using `claim --slots N` for a custom limit. Keep the ticket in
the session. Each claim takes the least recently released free slot and
creates an empty `.cargo-pool-<ticket>` directory in the checkout. Leave it
in place. It prevents a recreated workspace from inheriting an old ticket.

Use private outputs for custom profiles or targets (including `build.target`),
toolchain changes, alternate manifests or lockfiles, nested builds and
background consumers. Wait for each command to exit before reusing the slot.

**Release before renaming or removing the workspace**, even after failed tests.
Release cleans local packages from `Cargo.lock`, including nonmember paths,
in both dev/test and release/bench. Compatible Git and registry builds remain.
If cleanup fails, targets have been renamed or removed, or coverage is uncertain,
use `release TICKET --discard` to reset only this slot. Verify release.
Never run an unscoped `cargo clean` on a shared target.

## Recover safely

A short OS lock serializes transitions between free, held and busy. The
payload stays at `slot-N/target/`. Only the helper should use it.

- Run `reap` before claiming. It resets a held slot when its checkout path
  is both unregistered and gone. A forgotten checkout on disk stays protected.
  Run it from a replacement checkout to retire a claim whose local ticket
  directory is missing. Recovery discards the entire orphaned payload.
- Never reclaim a busy slot by age. An interrupted command may have live
  children. Skip damaged slots. For manual repair, stop all pool users,
  verify the affected slot and remove only that slot. Preserve `pool.lock`,
  the main target and other owners' data.
