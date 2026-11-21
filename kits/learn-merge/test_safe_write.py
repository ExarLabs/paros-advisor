#!/usr/bin/env python3
"""Tests for safe_write.py and the conflict protection in learn_merge.py, in a temp folder.

Cases: (1) a write to an unchanged file goes through; (2) a file changed meanwhile raises Conflict;
(3) a missing file is created only if it is still missing; (4) learn_merge --expect-hash with an
old hash refuses without writing; (5) on a concurrent write learn_merge re-reads, the other write
survives and the rule goes in exactly once; (6) a held lock waits then raises, an abandoned lock is
taken over.

Run: python test_safe_write.py   (exit code 0 = all passed)
"""
import io
import os
import sys
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp(prefix="paros-safewrite-")
os.environ["PAROS_LOCK_DIR"] = os.path.join(tmp, "locks")
sys.path.insert(0, HERE)
import safe_write  # noqa: E402
import learn_merge  # noqa: E402

fails = []


def check(name, cond):
    print(("ok    " if cond else "FAIL  ") + name)
    if not cond:
        fails.append(name)


def w(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)


def r(p):
    with io.open(p, encoding="utf-8", newline="") as f:
        return f.read()


p = os.path.join(tmp, "a.md")
w(p, "one\n")
h = safe_write.file_hash(p)
safe_write.write_if_unchanged(p, "two\n", h)
check("writes an unchanged file", r(p) == "two\n")
try:
    safe_write.write_if_unchanged(p, "three\n", h)
    check("old hash raises Conflict", False)
except safe_write.Conflict:
    check("old hash raises Conflict", r(p) == "two\n")
q = os.path.join(tmp, "new.md")
safe_write.write_if_unchanged(q, "new\n", None)
try:
    safe_write.write_if_unchanged(q, "overwrite\n", None)
    check("does not re-create an existing file", False)
except safe_write.Conflict:
    check("does not re-create an existing file", r(q) == "new\n")
check("no temp file left behind", not [x for x in os.listdir(tmp) if ".tmp-" in x])

cur = os.path.join(tmp, "skill", "CURRENT.md")
os.makedirs(os.path.dirname(cur))
base = "---\ntitle: x\nversion: 0.1.0\n---\n\n# X\n\n## Heuristics\n\n- an old line\n"
w(cur, base)
rule = "Check the conflict protection before every release."
old = safe_write.file_hash(cur)
w(cur, base.replace("an old line", "an old line, fixed by hand meanwhile"))
try:
    learn_merge.main(["add", cur, "--section", "Heuristics", "--text", rule, "--reason", "test", "--expect-hash", old])
    refused = False
except SystemExit:
    refused = True
check("--expect-hash with an old hash refuses", refused and rule not in r(cur))

orig_snapshot = learn_merge.snapshot
state = {"done": False}


def racing_snapshot(*a, **k):
    orig_snapshot(*a, **k)
    if not state["done"]:
        state["done"] = True
        w(cur, r(cur).replace("# X", "# X (written by another machine)"))


learn_merge.snapshot = racing_snapshot
learn_merge.main(["add", cur, "--section", "Heuristics", "--text", rule, "--reason", "test"])
learn_merge.snapshot = orig_snapshot
out = r(cur)
check("the other write survives", "(written by another machine)" in out)
check("the rule went in exactly once", out.count(rule) == 1)

lp = os.path.join(tmp, "lock.md")
held = threading.Event()


def holder():
    with safe_write.lock(lp):
        held.set()
        time.sleep(1.5)


t = threading.Thread(target=holder)
t.start()
held.wait()
try:
    with safe_write.lock(lp, timeout=0.5):
        check("a held lock raises Conflict", False)
except safe_write.Conflict:
    check("a held lock raises Conflict", True)
t.join()
with safe_write.lock(lp, timeout=1):
    check("a released lock is acquired", True)
stale = safe_write._lock_path(lp)
w(stale, "{}")
os.utime(stale, (time.time() - 600, time.time() - 600))
with safe_write.lock(lp, timeout=1):
    check("an abandoned lock is taken over", True)

print("\ntemp folder:", tmp)
print("RESULT:", "all passed" if not fails else "FAILED: " + ", ".join(fails))
sys.exit(1 if fails else 0)
