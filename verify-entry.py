#!/usr/bin/env python3
"""Local verification for the Madam Moiselle Perfume entry.

Runs main.py twice into fresh output dirs and checks:
- both runs exit 0
- entry.txt outputs are byte-identical (determinism)
- gate: UTF-8, 1-280 chars, not only whitespace
"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")


def run_once():
    tmp = tempfile.mkdtemp(prefix="mf-perfume-verify-")
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
    r = subprocess.run([sys.executable, MAIN], env=env,
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(f"main.py failed: {r.stderr.strip()}", file=sys.stderr)
        sys.exit(1)
    with open(os.path.join(tmp, "entry.txt"), "rb") as f:
        return f.read()


def main():
    a = run_once()
    b = run_once()
    if a != b:
        print("FAIL: outputs differ between runs", file=sys.stderr)
        sys.exit(1)
    text = a.decode("utf-8")
    if not (1 <= len(text) <= 280) or not text.strip():
        print(f"FAIL: gate check, length {len(text)}", file=sys.stderr)
        sys.exit(1)
    print(f"PASS: deterministic, {len(text)} chars, gate OK")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
