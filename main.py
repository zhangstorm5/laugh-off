#!/usr/bin/env python3
"""make.fun entry: The One-Line Laugh-Off. Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR). Standard library only, no network, deterministic."""
import os
from pathlib import Path
TEXT = ("My bank called to check on me because my account has started spending money like it just got dumped and wants revenge.")
EXPECTED_LENGTH = 118
assert len(TEXT) == EXPECTED_LENGTH, f"entry must be {EXPECTED_LENGTH} characters, got {len(TEXT)}"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(TEXT, encoding="utf-8")
written = out_path.read_text(encoding="utf-8")
assert written == TEXT, "written entry does not match"
