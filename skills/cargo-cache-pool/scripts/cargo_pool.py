"""Coordinate a local Cargo cache pool for cooperating jj workspaces (Python 3.11+)."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import time
import tomllib
from uuid import uuid4


def jj(*args: str) -> str:
    return subprocess.check_output(
        ["jj", "--ignore-working-copy", "--no-pager", *args], encoding="utf-8"
    ).rstrip("\r\n")


def inventory() -> dict[str, Path]:
    rows = jj("workspace", "list", "-T", r'json(name) ++ "\t" ++ json(root) ++ "\n"')
    roots = {}
    for row in rows.splitlines():
        name, root = map(json.loads, row.split("\t"))
        if not root or not Path(root).is_absolute():
            raise ValueError("Incomplete jj workspace inventory")
        roots[name] = Path(root).resolve()
    return roots


def direct(path: Path) -> Path:
    """Never follow a redirected pool component, including Windows junctions."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return path
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"Redirected pool path: {path}")
    return path


@contextmanager
def locked(pool: Path):
    lock = direct(pool / "pool.lock")
    if any(pool.iterdir()) and not lock.exists():
        raise ValueError(f"Unrecognized pool: {pool}")
    with lock.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX)
        ignore = direct(pool / ".gitignore")
        contents = "# cargo-cache-pool\n*\n"
        if not ignore.exists() and all(p == lock for p in pool.iterdir()):
            ignore.write_text(contents, encoding="utf-8")
        if ignore.read_text(encoding="utf-8") != contents:
            raise ValueError(f"Unrecognized pool: {pool}")
        yield


def marker(slot: Path) -> Path:
    (state,) = (p for p in direct(slot).iterdir() if p.name != "target")
    if not direct(state).is_file():
        raise ValueError("Invalid state marker")
    return state


def states(pool: Path):
    """Inspect under pool.lock. A damaged slot still counts against capacity."""
    for slot in pool.iterdir():
        if not re.fullmatch(r"slot-\d+", slot.name):
            continue
        try:
            state = marker(slot)
            target = direct(slot / "target")
            if target.exists() and not target.is_dir():
                raise ValueError("Invalid Cargo target")
            if re.fullmatch(r"free\.\d+", state.name):
                yield state, None
                continue
            if not re.fullmatch(r"(held|busy)\.[\w-]+\.[0-9a-f]{32}", state.name):
                raise ValueError("Unknown state")
            record = json.loads(state.read_text(encoding="utf-8"))
            root = Path(record["root"])
            if (not root.is_absolute() or not Path(record["cwd"]).is_relative_to(root)
                    or not isinstance(record["name"], str) or "packages" not in record):
                raise ValueError("Invalid owner")
            yield state, record
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(f"Skipping {slot}: {error}", file=sys.stderr)


def move(state: Path, new: str, record: dict | None = None) -> Path:
    if marker(state.parent) != state:
        raise ValueError("Slot state changed")
    if record is not None:
        state.write_text(json.dumps(record), encoding="utf-8")
    return state.rename(state.with_name(new))


def receipt(root: Path, ticket: str) -> Path:
    # An empty directory is local to this checkout and invisible to jj.
    return root / f".cargo-pool-{ticket}"


def claim(pool: Path, root: Path, name: str, capacity: int) -> str:
    free = []
    for state, record in states(pool):
        if record is None and int(state.parent.name[5:]) <= capacity:
            free.append((int(state.suffix[1:]), state))
        elif record and (record["name"] == name or Path(record["root"]) == root):
            raise ValueError("Already assigned. Use the original ticket or a private target")
    if free:
        _, state = min(free)
    else:
        for i in range(1, capacity + 1):
            slot = pool / f"slot-{i}"
            try:
                slot.mkdir()
            except FileExistsError:
                continue
            state = slot / "free.0"
            state.touch(exist_ok=False)
            break
        else:
            raise ValueError("Pool full. Use a private target")

    ticket = uuid4().hex
    label = re.sub(r"[^a-zA-Z0-9_-]", "_", name)[:40]
    record = dict(name=name, root=str(root), cwd=str(Path.cwd()), packages=[])
    receipt(root, ticket).mkdir()
    move(state, f"held.{label}.{ticket}", record)
    return ticket


def reserve(pool: Path, root: Path, name: str, ticket: str) -> tuple[Path, dict]:
    for state, record in states(pool):
        if state.name.startswith("held.") and state.suffix == "." + ticket:
            if (record["name"], Path(record["root"]), Path(record["cwd"])) != (name, root, Path.cwd()):
                raise ValueError("Different workspace or Cargo root")
            if not direct(receipt(root, ticket)).is_dir():
                raise ValueError("Checkout replaced or ticket missing")
            return move(state, "busy." + state.name[5:]), record
    raise ValueError("Ticket is busy, stale or unknown")


def finish(pool: Path, busy: Path, record: dict | None = None) -> None:
    with locked(pool):
        name = f"free.{time.time_ns()}" if record is None else "held." + busy.name[5:]
        move(busy, name, record)


def local_packages() -> set[str]:
    # Path packages have no source, including excluded crates and local patches.
    with Path("Cargo.lock").open("rb") as f:
        packages = tomllib.load(f)["package"]
    names = {p["name"] for p in packages if "source" not in p}
    if not names or any(not name or name.startswith("-") for name in names):
        raise ValueError("No local packages in Cargo.lock")
    return names


def clean(record: dict, env: dict) -> None:
    names = local_packages()
    if record["packages"] is None or not names.issuperset(record["packages"]):
        raise ValueError("Cannot account for all previous local packages")
    packages = [arg for name in sorted(names) for arg in ("-p", name)]
    for profile in ("dev", "release"):
        subprocess.run(["cargo", "clean", "--offline", "--locked", "--profile", profile,
                        *packages], env=env, check=True)


def discard(pool: Path, busy: Path) -> None:
    slot = busy.parent
    if slot.parent != pool or not re.fullmatch(r"slot-\d+", slot.name) or marker(slot) != busy:
        raise ValueError("Cannot verify slot ownership")
    target = direct(slot / "target")
    if target.exists():
        shutil.rmtree(target)


def operate(pool: Path, busy: Path, record: dict, args: argparse.Namespace) -> int:
    target = str(busy.parent / "target")
    env = dict(os.environ, CARGO_TARGET_DIR=target, CARGO_BUILD_BUILD_DIR=target)
    status = 0
    try:
        if args.action == "run":
            status = subprocess.run(["cargo", *args.cargo_args], env=env).returncode
            if record["packages"] is not None:
                try:
                    record["packages"] = sorted(set(record["packages"]) | local_packages())
                except (OSError, ValueError, KeyError):
                    record["packages"] = None
        elif args.discard:
            discard(pool, busy)
        else:
            clean(record, env)
        if args.action == "release":
            receipt(Path(record["root"]), args.ticket).rmdir()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError):
        finish(pool, busy, record)
        raise
    finish(pool, busy, record if args.action == "run" else None)
    return status


def orphan(pool: Path, main: str, current: Path) -> Path | None:
    # Check the registration, checkout and marker together before reserving.
    with locked(pool):
        roots = inventory()
        if roots.get(main) != pool.parent.parent:
            raise ValueError("Main checkout changed")
        for state, data in states(pool):
            if not state.name.startswith("held."):
                continue
            root = Path(data["root"])
            if root == current and root in roots.values():
                # A replacement checkout can detect reuse of both name and path.
                check = receipt(root, state.suffix[1:])
            elif root not in roots.values():
                check = root
            else:
                continue
            try:
                check.lstat()
            except FileNotFoundError:
                return move(state, "busy." + state.name[5:])
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--main", default="default", help="verified main jj workspace name")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("claim").add_argument("--slots", type=int, default=3)
    build = commands.add_parser("run")
    build.add_argument("ticket")
    build.add_argument("cargo_args", nargs=argparse.REMAINDER)
    clean = commands.add_parser("release")
    clean.add_argument("ticket")
    clean.add_argument("--discard", action="store_true", help="reset this slot's whole payload")
    commands.add_parser("reap")
    args = parser.parse_args()

    root = Path(jj("workspace", "root")).resolve(strict=True)
    primary = Path(jj("workspace", "root", "--name", args.main)).resolve(strict=True)
    pool = direct(direct(primary / ".cache") / "cargo-pool")
    if args.action == "reap":
        while pool.exists() and (busy := orphan(pool, args.main, root)):
            discard(pool, busy)
            finish(pool, busy)
            print(f"Reset {busy.parent.name}")
        return 0
    if root == primary:
        raise ValueError("Use the main checkout's own target directly")
    if args.action == "claim" and args.slots < 1:
        raise ValueError("Expected a positive slot limit")
    if args.action != "release" or not args.discard:
        manifest = subprocess.check_output(
            ["cargo", "locate-project", "--workspace", "--message-format", "plain"],
            encoding="utf-8",
        ).rstrip("\r\n")
        if Path(manifest).resolve() != Path.cwd() / "Cargo.toml" or os.environ.get("CARGO_BUILD_TARGET"):
            raise ValueError("Use the Cargo workspace root and default host target")
    if args.action == "run":
        cmd = args.cargo_args
        if not cmd or cmd[0] not in {"build", "test", "check", "run", "clippy", "bench"}:
            raise ValueError("Expected cargo build, test, check, run, clippy or bench arguments")
        options = cmd[:cmd.index("--")] if "--" in cmd else cmd
        overrides = {"--target-dir", "--build-dir", "--config", "--manifest-path", "--lockfile-path",
                     "--target", "--profile", "--artifact-dir", "--out-dir"}
        if any(a.split("=")[0] in overrides or a.startswith(("-C", "-Z")) for a in options):
            raise ValueError("Use a private target for custom paths, profiles or targets")
    if args.action == "claim":
        pool.mkdir(parents=True, exist_ok=True)
    with locked(pool):
        roots = inventory()
        names = [name for name, path in roots.items() if path == root]
        if len(names) != 1 or roots.get(args.main) != primary:
            raise ValueError("Cannot identify workspace roots")
        if args.action == "claim":
            print(claim(pool, root, names[0], args.slots))
            return 0
        busy, record = reserve(pool, root, names[0], args.ticket)
    return operate(pool, busy, record, args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"cargo-cache-pool: {error}")
