"""Exercise the installed helper's command interface with local jj and Cargo fixtures."""

from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/cargo-cache-pool/scripts/cargo_pool.py"


@unittest.skipUnless(all(shutil.which(c) for c in ("jj", "cargo", "git")), "requires jj, Cargo and Git")
class CachePoolTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="cache-pool-")
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.main = self.home / "main"
        self.pool = self.main / ".cache/cargo-pool"
        config = self.home / "jj.toml"
        config.write_text('[user]\nname="Pool"\nemail="pool@example.invalid"\n[signing]\nbehavior="drop"\n')
        self.env = dict(os.environ, JJ_CONFIG=str(config), CARGO_HOME=str(self.home / "cargo"),
                        CARGO_TARGET_DIR=str(self.main / "target"),
                        CARGO_BUILD_BUILD_DIR=str(self.main / "other"))
        self.ok(self.cmd(self.home, "jj", "git", "init", self.main))
        self.a = self.workspace("A")
        self.b = self.workspace("B")

    def cmd(self, cwd, *args):
        return subprocess.run(args, cwd=cwd, env=self.env, capture_output=True,
                              encoding="utf-8", errors="replace", timeout=90)

    def ok(self, result):
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout.strip()

    def invoke(self, cwd, *args):
        return self.cmd(cwd, sys.executable, "-B", SCRIPT, *args)

    def workspace(self, name):
        root = self.home / name
        self.ok(self.cmd(self.main, "jj", "workspace", "add", "--name", name, root))
        (root / "src").mkdir()
        (root / "Cargo.toml").write_text('[package]\nname="probe"\nversion="0.1.0"\nedition="2021"\n')
        (root / "src/main.rs").write_text("fn main() {}\n")
        return root

    def claim(self, root):
        return self.ok(self.invoke(root, "claim"))

    def target(self, ticket):
        matches = list(self.pool.glob(f"slot-*/held.*.{ticket}"))
        self.assertEqual(len(matches), 1)
        return matches[0].parent / "target"

    def test_concurrent_claims_capacity_and_stale_release(self):
        self.assertNotEqual(self.invoke(self.main, "claim").returncode, 0)
        self.assertFalse(self.pool.exists())
        with ThreadPoolExecutor(2) as workers:
            results = list(workers.map(lambda root: self.invoke(root, "claim", "--slots", "1"),
                                       (self.a, self.b)))
        winners = [i for i, result in enumerate(results) if result.returncode == 0]
        self.assertEqual(len(winners), 1, results)
        i = winners[0]
        root, other = (self.a, self.b) if i == 0 else (self.b, self.a)
        first = self.ok(results[i])
        self.assertNotEqual(self.invoke(root, "claim").returncode, 0)
        self.assertNotEqual(self.invoke(other, "release", first, "--discard").returncode, 0)
        self.ok(self.invoke(root, "release", first, "--discard"))
        second = self.claim(root)
        self.assertNotEqual(first, second)
        self.assertNotEqual(self.invoke(root, "release", first, "--discard").returncode, 0)
        self.assertNotEqual(self.invoke(root, "run", second, "check", "--target-dir=elsewhere").returncode, 0)
        self.ok(self.cmd(root, "jj", "new"))
        self.ok(self.invoke(root, "run", second, "check", "--offline"))
        self.ok(self.invoke(root, "release", second))
        self.assertFalse(list(root.glob(".cargo-pool-*")))
        self.assertEqual(self.ok(self.cmd(self.main, "jj", "file", "list")), "")

    def test_lru_and_orphan_recovery_require_missing_registration_and_path(self):
        first, second = self.claim(self.a), self.claim(self.b)
        oldest = self.target(second)
        self.ok(self.invoke(self.b, "release", second, "--discard"))
        self.assertNotEqual(self.invoke(self.b, "claim", "--slots", "1").returncode, 0)
        self.ok(self.invoke(self.a, "release", first, "--discard"))
        current = self.claim(self.a)
        self.assertEqual(self.target(current), oldest)
        oldest.mkdir()
        (oldest / "orphan").write_text("old")
        self.ok(self.cmd(self.main, "jj", "workspace", "forget", "A"))
        self.ok(self.invoke(self.main, "reap"))
        self.assertTrue((oldest / "orphan").exists())
        self.a.rename(self.home / "forgotten")
        self.ok(self.invoke(self.main, "reap"))
        self.assertFalse(oldest.exists())
        self.assertTrue(list(oldest.parent.glob("free.*")))

    def test_recreated_workspace_cannot_run_previous_checkout_binary(self):
        (self.a / "src/main.rs").write_text('fn main() { println!("old"); }')
        (self.b / "src/main.rs").write_text('fn main() { println!("new"); }')
        first = self.claim(self.a)
        self.assertEqual(self.ok(self.invoke(self.a, "run", first, "run", "--offline")), "old")
        self.ok(self.cmd(self.main, "jj", "workspace", "forget", "A"))
        self.a.rename(self.home / "retired")
        self.workspace("A")
        # Preserve an mtime older than the previous binary.
        (self.b / "src/main.rs").replace(self.a / "src/main.rs")
        stale = self.invoke(self.a, "run", first, "run", "--offline")
        self.assertNotEqual(stale.returncode, 0, stale.stdout)
        self.ok(self.invoke(self.a, "reap"))
        fresh = self.ok(self.invoke(self.a, "claim", "--slots", "1"))
        self.assertEqual(self.ok(self.invoke(self.a, "run", fresh, "run", "--offline")), "new")

    def test_interrupted_slot_does_not_block_other_owners(self):
        first, second = self.claim(self.a), self.claim(self.b)
        damaged = self.target(first).parent
        (damaged / "unexpected").touch()
        self.ok(self.invoke(self.b, "release", second, "--discard"))
        self.ok(self.invoke(self.main, "reap"))
        self.assertNotEqual(self.target(self.claim(self.b)).parent, damaged)
        self.assertTrue((damaged / "unexpected").exists())

    def test_removed_package_requires_reset_before_handoff(self):
        ticket = self.claim(self.a)
        target = self.target(ticket)
        self.ok(self.invoke(self.a, "run", ticket, "check", "--offline"))
        manifest = self.a / "Cargo.toml"
        manifest.write_text(manifest.read_text().replace("probe", "renamed"))
        self.ok(self.invoke(self.a, "run", ticket, "check", "--offline"))
        result = self.invoke(self.a, "release", ticket)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("previous local packages", result.stderr)
        self.assertNotEqual(self.invoke(self.b, "claim", "--slots", "1").returncode, 0)
        self.ok(self.invoke(self.a, "release", ticket, "--discard"))
        self.assertFalse(target.exists())
        self.assertEqual(self.target(self.claim(self.b)), target)

    def test_busy_slot_blocks_release_but_other_slot_can_build(self):
        (self.a / "src/main.rs").write_text("""
fn main() {
    std::fs::write("started", "1").unwrap();
    for _ in 0..600 {
        if std::path::Path::new("stop").exists() { std::process::exit(17); }
        std::thread::sleep(std::time::Duration::from_millis(100));
    }
}
""")
        first = self.claim(self.a)
        target = self.target(first)
        with ThreadPoolExecutor(1) as worker:
            job = worker.submit(self.invoke, self.a, "run", first, "run", "--offline")
            try:
                for _ in range(400):
                    if job.done():
                        self.fail(job.result().stderr)
                    if (self.a / "started").exists():
                        break
                    time.sleep(.1)
                self.assertTrue((self.a / "started").exists())
                self.assertNotEqual(self.invoke(self.a, "release", first, "--discard").returncode, 0)
                # Even losing the checkout's local ticket cannot authorize
                # recovery while the child is using the slot.
                (self.a / f".cargo-pool-{first}").rmdir()
                self.ok(self.invoke(self.a, "reap"))
                self.assertTrue(target.exists())
                second = self.claim(self.b)
                self.ok(self.invoke(self.b, "run", second, "check", "--offline"))
            finally:
                (self.a / "stop").touch()
        self.assertEqual(job.result().returncode, 17)
        self.ok(self.invoke(self.a, "reap"))
        self.assertFalse(target.exists())

    def test_handoff_rebuilds_local_code_and_keeps_git_dependency(self):
        dep = self.home / "immutable"
        (dep / "src").mkdir(parents=True)
        (dep / "Cargo.toml").write_text('[package]\nname="immutable"\nversion="0.1.0"\n')
        (dep / "src/lib.rs").write_text("pub const VALUE: i32 = 42;")
        self.ok(self.cmd(dep, "git", "init"))
        self.ok(self.cmd(dep, "git", "add", "."))
        self.ok(self.cmd(dep, "git", "-c", "user.name=Pool", "-c", "user.email=p@example.invalid",
                         "-c", "commit.gpgsign=false", "commit", "-m", "local dependency"))
        for root in (self.a, self.b):
            (root / "side/src").mkdir(parents=True)
            (root / "side/Cargo.toml").write_text('[package]\nname="side"\nversion="0.1.0"\n')
            (root / "side/src/lib.rs").write_text(f'pub const VALUE: &str = "{root.name}";')
            with (root / "Cargo.toml").open("a") as f:
                f.write('[workspace]\nexclude=["side"]\n[dependencies]\nside={path="side"}\n'
                        f'immutable={{git="{dep.as_uri()}"}}\n')
            (root / "stamp").write_text(root.name)
            (root / "build.rs").write_text("""
fn main() {
    println!("cargo:rerun-if-changed=stamp");
    println!("cargo:rustc-env=STAMP={}", std::fs::read_to_string("stamp").unwrap());
}
""")
            (root / "src/main.rs").write_text('fn main() { println!("' + root.name +
                ' {} {} {}", env!("STAMP"), side::VALUE, immutable::VALUE); }')
            self.ok(self.cmd(root, "cargo", "generate-lockfile"))
        first = self.claim(self.a)
        target = self.target(first)
        for profile in ([], ["--release"]):
            result = self.invoke(self.a, "run", first, "run", "--offline", *profile)
            self.assertEqual(self.ok(result), "A A A 42")
        self.ok(self.invoke(self.a, "release", first))
        second = self.claim(self.b)
        self.assertEqual(self.target(second), target)
        for profile in ([], ["--release"]):
            result = self.invoke(self.b, "run", second, "run", "--offline", "-v", *profile)
            self.assertEqual(self.ok(result), "B B B 42", result.stderr)
            self.assertIn("Fresh immutable", result.stderr)
        self.assertFalse((self.main / "target").exists())
        self.assertFalse((self.main / "other").exists())
        (self.b / "Cargo.lock").unlink()
        self.assertNotEqual(self.invoke(self.b, "release", second).returncode, 0)
        self.assertEqual(self.target(second), target)
        self.ok(self.invoke(self.b, "release", second, "--discard"))
        self.assertFalse(target.exists())
