"""Fastest CSV Dedupe Sprint: emit the Node program for the judge.

This is a judged-text bounty: the entry writes one text file,
/output/entry.txt, holding the complete main.mjs program. The same
program also sits in this repo as main.mjs so it can be run and
tested directly. Design notes:

- One pass over the input; a Set gives O(1) duplicate checks, so the
  whole dedupe is linear instead of quadratic.
- The header is emitted once, unchanged, and never treated as a
  data row; data rows keep first-occurrence order.
- A single trailing empty line is ignored, CRLF endings are
  normalised to LF, and every output line ends with a newline.
- Every /input/<id>.in file maps to /output/<id>.out.
"""

from pathlib import Path

PROGRAM = """// Fast CSV dedupe: one pass, hash-set lookup, first occurrence wins.
import {readdirSync as rd, readFileSync as rf,
        writeFileSync as wf, mkdirSync as md} from 'node:fs';

md('/output', {recursive: true});
for (const f of rd('/input').filter(n => n.endsWith('.in'))) {
  const lines = rf('/input/' + f, 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop(); // single trailing empty line
  const out = '/output/' + f.slice(0, -3) + '.out';
  if (!lines.length) { wf(out, ''); continue; }
  const seen = new Set();
  const kept = [lines[0].replace(/\\r$/, '')]; // header, once, unchanged
  for (let i = 1; i < lines.length; i++) {
    const row = lines[i].replace(/\\r$/, '');
    if (!seen.has(row)) { seen.add(row); kept.push(row); }
  }
  wf(out, kept.join('\\n') + '\\n');
}
"""

TARGET = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(PROGRAM) <= 1000, "judged text must fit the gate"
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(PROGRAM, encoding="utf-8")
    print(f"wrote {len(PROGRAM)} characters to {TARGET}")


if __name__ == "__main__":
    main()
