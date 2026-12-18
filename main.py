#!/usr/bin/env python3
"""Write the Node CSV dedupe program to /output/entry.txt."""

from pathlib import Path

ENTRY = """// main.mjs — one-pass CSV dedupe; latin1 keeps every byte exact.
import {readFileSync, writeFileSync, readdirSync, mkdirSync} from 'node:fs';
const id = readdirSync('/input').find(f => f.endsWith('.in'));
const lines = readFileSync('/input/' + id, 'latin1').split('\\n');
if (lines.at(-1) === '') lines.pop(); // one trailing empty line ignored
const seen = new Set(), out = lines.length ? [lines[0]] : []; // header once
for (let i = 1; i < lines.length; i++) {
  const row = lines[i], n = seen.size;
  seen.add(row);
  if (seen.size > n) out.push(row); // first occurrence, original order
}
mkdirSync('/output', {recursive: true});
writeFileSync('/output/' + id.replace(/\\.in$/, '.out'),
  out.length ? out.join('\\n') + '\\n' : '', 'latin1');
"""


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if len(entry) > 1000:
        raise ValueError(f"entry is {len(entry)} characters; limit is 1000")
    for required in ("main.mjs", "/input/", "/output/", "new Set()",
                     "lines[0]", "seen.add(row)"):
        if required not in entry:
            raise ValueError(f"entry is missing: {required}")
    if not entry.endswith("\n"):
        raise ValueError("entry must end with a newline")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
