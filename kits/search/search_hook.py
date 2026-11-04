#!/usr/bin/env python3
"""PAROS search kit (P06): a PreToolUse hook on Grep that sends knowledge questions to the index first.

Why: a written rule ("search the index first") rarely beats an agent's built-in reflex. Measured
in a real vault over 30 days: the Grep tool ran about three times as often as the index search,
although the entry file said index first. A hook acts at the moment of decision instead.

What it does:
- If a Grep looks like a plain knowledge question (words, not code and not a regex), and search.py
  has not run in the last 10 minutes, it stops the FIRST such Grep and tells the agent how to ask
  the index instead.
- The same Grep goes through on the second try (when the index is not enough, or an exact string
  is really what is needed). Code, regexes, code file types and code folders are never touched.
- Every decision is logged to ~/.paros/logs/search_hook.jsonl, so you can measure how often it
  redirects and whether that helped.
- On any error it lets the Grep through: the hook must never block work.

Install (Claude Code): put this file next to search.py and add to the vault's .claude/settings.json:

    "PreToolUse": [{"matcher": "Grep", "hooks": [{"type": "command",
        "command": "python3 \\"$CLAUDE_PROJECT_DIR/<path>/search_hook.py\\" || python \\"$CLAUDE_PROJECT_DIR/<path>/search_hook.py\\"",
        "timeout": 5}]}]

Configuration:
    PAROS_SEARCH_CMD   the command the agent should run (default: python <this folder>/search.py)
"""
import hashlib
import json
import os
import re
import sys
import time

HOME = os.path.expanduser("~")
STATE_DIR = os.path.join(HOME, ".paros", "state", "search_hook")
LOG = os.path.join(HOME, ".paros", "logs", "search_hook.jsonl")
RUN_MARK = os.path.join(HOME, ".paros", "state", "search_last_run")
RECENT_SEARCH_SEC = 600

CODE_EXT = re.compile(r"\.(py|js|mjs|cjs|ts|tsx|jsx|json|ya?ml|toml|sh|ps1|css|scss|html?|sql|go|rs|java|cs|rb|php|xml|ini|cfg|lock)\b", re.I)
CODE_TYPES = {"py", "js", "ts", "json", "yaml", "toml", "sh", "css", "html", "sql", "go", "rust", "java", "cs", "ruby", "php", "xml"}
CODE_DIRS = re.compile(r"(^|[\\/])(\.claude|\.git|node_modules|scripts|src|dist|build|\.venv|venvs?)([\\/]|$)", re.I)
REGEX_HARD = re.compile(r"[\\\[\]{}()^$+?<>=;:@#\"'`/]")


def search_cmd(words):
    base = os.environ.get("PAROS_SEARCH_CMD")
    if not base:
        here = os.path.dirname(os.path.abspath(__file__))
        base = "python " + os.path.join(here, "search.py").replace("\\", "/")
    return f'{base} "{" ".join(words)}"'


def log(rec):
    try:
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        rec["ts"] = time.strftime("%Y-%m-%dT%H:%M:%S")
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except OSError:
        pass


def looks_like_knowledge(pattern):
    """Plain words, joined at most by | or .*, with nothing code-like."""
    p = pattern.strip()
    if len(p) < 3 or REGEX_HARD.search(p.replace(".*", " ")):
        return False
    words = [w for w in re.split(r"[\s|]+|\.\*", p) if w]
    if not words:
        return False
    for w in words:
        if "_" in w or re.search(r"[a-z][A-Z]", w) or re.fullmatch(r"[\d.,-]+", w):
            return False          # an identifier, camelCase or a number: code or an exact string
    return sum(ch.isalpha() for ch in p) >= 3


def targets_code(inp):
    t = (inp.get("type") or "").lower()
    g = inp.get("glob") or ""
    path = inp.get("path") or ""
    if t and t in CODE_TYPES:
        return True
    if g and CODE_EXT.search(g) and not re.search(r"\.md\b", g, re.I):
        return True
    return bool(path and (CODE_EXT.search(path) or CODE_DIRS.search(path)))


def recent_search():
    try:
        return time.time() - float(open(RUN_MARK, encoding="utf-8").read().strip()) < RECENT_SEARCH_SEC
    except (OSError, ValueError):
        return False


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    if data.get("tool_name") != "Grep":
        return 0
    inp = data.get("tool_input") or {}
    pattern = inp.get("pattern") or ""
    sid = (data.get("session_id") or "nosession")[:64]
    base = {"session": sid[:12], "pattern": pattern[:120], "path": (inp.get("path") or "")[:160]}

    if targets_code(inp) or not looks_like_knowledge(pattern):
        log({**base, "decision": "allow", "why": "code or exact string"})
        return 0
    if recent_search():
        log({**base, "decision": "allow", "why": "the index was searched in the last 10 minutes"})
        return 0

    key = hashlib.sha1(pattern.strip().lower().encode("utf-8")).hexdigest()[:16]
    state_file = os.path.join(STATE_DIR, re.sub(r"[^A-Za-z0-9_-]", "_", sid) + ".json")
    try:
        seen = set(json.load(open(state_file, encoding="utf-8")))
    except Exception:
        seen = set()
    if key in seen:
        log({**base, "decision": "allow", "why": "second try for the same pattern"})
        return 0
    seen.add(key)
    try:
        os.makedirs(STATE_DIR, exist_ok=True)
        json.dump(sorted(seen), open(state_file, "w", encoding="utf-8"))
    except OSError:
        pass

    words = [w for w in re.split(r"[\s|]+|\.\*", pattern) if w][:4]
    reason = (
        "This looks like a knowledge question, so search the index first (P06, index first): "
        f"{search_cmd(words)} (2 to 4 characteristic word stems; ranked by title and description). "
        "If the index is not enough, or you need an exact string, the same Grep goes through on the second try."
    )
    log({**base, "decision": "deny", "why": "knowledge question without an index search"})
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                                             "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)
