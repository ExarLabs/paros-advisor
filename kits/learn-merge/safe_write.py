#!/usr/bin/env python3
"""safe_write.py: conflict protection for writing a shared knowledge store (rules, memory, logs).

Why: the same vault is often written by more than one machine (a file sync keeps the last write)
and, on one machine, by more than one process (a learning review and a scheduled cycle). A plain
read-modify-write then silently drops whatever the other writer added in between.

The pattern is optimistic locking, as Anthropic describes it for production agent memory
(Lamis, Applied AI, AI DevCon 2026): hash before you draft, hash again before you write; if
they differ, re-read, redraft and try again.

Two layers:
  * optimistic check: remember the hash of what you read; write_if_unchanged() re-reads the
    file and raises Conflict if someone else wrote in the meantime. The write is atomic (a temp
    file in the same folder, then os.replace), so a half-written file never remains.
  * local lock: lock(path) serialises processes on one machine. The lock file lives outside the
    vault (default ~/.paros/run/locks, override with PAROS_LOCK_DIR) so it never syncs. A lock
    older than 120 seconds is treated as abandoned.

Across machines only the hash check helps (the lock is local). A sync that lands in the
milliseconds between the check and the replace can still overwrite; snapshots and the
integration log keep that recoverable.

Standard library only, Python 3.8+.
"""
import contextlib
import hashlib
import io
import json
import os
import socket
import time

LOCK_DIR = os.environ.get("PAROS_LOCK_DIR") or os.path.join(os.path.expanduser("~"), ".paros", "run", "locks")
STALE_SECONDS = 120


class Conflict(Exception):
    """The file changed since it was read (or the lock is held)."""

    def __init__(self, path, expected, found, msg=None):
        self.path, self.expected, self.found = path, expected, found
        super().__init__(msg or "file changed since it was read: %s (expected %s, found %s)" % (path, expected, found))


def digest(text):
    """Content hash (sha256, 16 hex chars) of text read without newline translation."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def file_hash(path):
    """The file's current hash, or None if it does not exist."""
    try:
        with io.open(path, encoding="utf-8", newline="") as f:
            return digest(f.read())
    except FileNotFoundError:
        return None


def write_if_unchanged(path, text, expected):
    """Write only if the file's hash is still `expected` (None: the file must not exist yet).
    Atomic replace, no newline translation."""
    found = file_hash(path)
    if found != expected:
        raise Conflict(path, expected, found)
    d = os.path.dirname(os.path.abspath(path))
    tmp = os.path.join(d, ".%s.tmp-%d" % (os.path.basename(path), os.getpid()))
    with io.open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, path)


def _lock_path(path):
    key = hashlib.sha1(os.path.abspath(path).encode("utf-8")).hexdigest()[:16]
    return os.path.join(LOCK_DIR, key + ".lock")


@contextlib.contextmanager
def lock(path, timeout=30.0):
    """Local inter-process lock on one target file. Waits up to `timeout` seconds, then Conflict."""
    os.makedirs(LOCK_DIR, exist_ok=True)
    lp = _lock_path(path)
    deadline = time.time() + timeout
    while True:
        try:
            fd = os.open(lp, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            with os.fdopen(fd, "w") as f:
                json.dump({"pid": os.getpid(), "host": socket.gethostname(), "path": os.path.abspath(path),
                           "since": time.time()}, f)
            break
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(lp) > STALE_SECONDS:
                    os.remove(lp)
                    continue
            except FileNotFoundError:
                continue
            if time.time() > deadline:
                raise Conflict(path, None, None, "another process is writing the target (lock: %s)" % lp)
            time.sleep(0.2)
    try:
        yield
    finally:
        try:
            os.remove(lp)
        except FileNotFoundError:
            pass
