#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Fastest CSV Dedupe Sprint in Node — make.fun entry.

Writes the Node program to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output), validating the sealed 1-1000 character gate.
Standard library only.
"""

import os
from pathlib import Path

# One pass, whole-line compare: quoted commas can never break
# dedupe because fields are never parsed. Set.add doubles as the
# lookup — size grows only on a first occurrence. The header is
# seeded into output but not the seen-set, so a data row equal to
# the header still counts as a first data occurrence. One trailing
# empty line is dropped; join + newline ends every line cleanly.
ENTRY = """// main.mjs — CSV dedupe: header once, first occurrence kept, in order.
import {mkdirSync,readdirSync,readFileSync,writeFileSync} from 'node:fs';
mkdirSync('/output',{recursive:true});
for (const name of readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = readFileSync('/input/'+name,'utf8').split('\\n');
  if (lines.at(-1)==='') lines.pop();
  const seen = new Set(), out = lines.length ? [lines[0]] : [];
  for (let i=1;i<lines.length;i++) {
    const before = seen.size;
    seen.add(lines[i]);
    if (seen.size>before) out.push(lines[i]);
  }
  writeFileSync('/output/'+name.slice(0,-3)+'.out', out.length ? out.join('\\n')+'\\n' : '');
}"""
MAX_CHARS = 1000


def validate(text: str) -> None:
    """Enforce the sealed gate plus the brief's required parts."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    for part in ("main.mjs", "/input/", "/output/", "new Set()", "lines[0]",
                 "endsWith('.in')", "lines.pop()", "seen.size>before"):
        if part not in text:
            raise ValueError(f"program missing required part: {part}")
    if text.count("{") != text.count("}"):
        raise ValueError("braces must be balanced")
    if "readFileSync" not in text or "writeFileSync" not in text:
        raise ValueError("program must read input and write output")


def main() -> None:
    """Validate, write entry.txt, and verify it round-trips."""
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    if target.read_text(encoding="utf-8") != ENTRY:
        raise RuntimeError("entry.txt round-trip mismatch")
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
