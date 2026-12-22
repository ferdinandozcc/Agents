"""Find keys and tokens in the files git tracks. CI fails if there is one.

    python tools/secret_scan.py            # scan every tracked file
    python tools/secret_scan.py a.py b.md  # scan these files

Keys belong in the environment or in GitHub's repository secrets, never in code, a prompt, a case, a trace or
a doc. This looks for the shapes real keys have. It prints where it found one and which kind, never the value.

It is a net with known holes: a secret with no recognisable shape gets through. Rotate anything it finds.
Removing the line is not enough, because the key stays in the history.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 2_000_000

RULES: list[tuple[str, re.Pattern[str]]] = [
    ("Anthropic API key", re.compile(r"sk-ant-[A-Za-z0-9_-]{24,}")),
    ("OpenAI-style API key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{32,}")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})")),
    ("AWS access key id", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{20,}")),
    ("private key", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
    ("key or token assigned in a file", re.compile(
        r"""(?ix)\b[A-Z0-9_]*(?:API_?KEY|SECRET|TOKEN|PASSWORD)[A-Z0-9_]*\s*[:=]\s*["']?(?P<value>[A-Za-z0-9/+_.-]{24,})""")),
]
# A value that says it is a placeholder is not a secret.
PLACEHOLDER = re.compile(r"(?i)your|example|placeholder|changeme|xxxx|\.\.\.|test-key|fake|dummy|<|\$\{|secrets\.")


def findings(text: str) -> list[tuple[int, str]]:
    """(line number, kind) for each line that holds something shaped like a secret."""
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        for kind, pattern in RULES:
            m = pattern.search(line)
            if not m:
                continue
            value = m.groupdict().get("value") or m.group(0)
            if PLACEHOLDER.search(value) or len(set(value)) < 8:      # "aaaaaaaa..." is nobody's key
                continue
            found.append((n, kind))
            break
    return found


def tracked() -> list[Path]:
    git = shutil.which("git") or "git"
    out = subprocess.run([git, "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True, check=True).stdout  # noqa: S603  fixed arguments
    return [ROOT / name for name in out.split("\0") if name]


def scan(paths: list[Path]) -> list[tuple[Path, int, str]]:
    hits = []
    for path in paths:
        if not path.is_file() or path.stat().st_size > MAX_BYTES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue                                                  # images and fonts
        hits += [(path, n, kind) for n, kind in findings(text)]
    return hits


def main(argv: list[str]) -> int:
    paths = [Path(a).resolve() for a in argv] if argv else tracked()
    hits = scan(paths)
    for path, n, kind in hits:
        shown = path.relative_to(ROOT) if ROOT in path.parents else path
        print(f"{shown}:{n}: {kind}", file=sys.stderr)
    if hits:
        print(f"{len(hits)} possible secret(s). Rotate each one, then remove it.", file=sys.stderr)
        return 1
    print(f"no secrets found in {len(paths)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
