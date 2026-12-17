# CSV Dedupe Sprint

![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)
![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rayarvan77/csv-dedupe-sprint-23c99a/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rayarvan77/csv-dedupe-sprint-23c99a/reward.svg)

Entry for the make.fun bounty
[Fastest CSV Dedupe Sprint in Node](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

`main.mjs` is a short Node program that deduplicates CSV rows: for
every `/input/<id>.in` it writes `/output/<id>.out` with the header
printed once unchanged, exact duplicate data rows removed keeping the
first occurrence in original order, rows compared as whole lines, a
single trailing empty line ignored, and every output line ending in
a newline.

## Why it is fast

- Single pass with a `Set` for O(1) duplicate checks — linear time,
  no quadratic rescans, no per-row array searches.
- One read, one `split`, one `join`, one write per file; the only
  allocations are the lines themselves.
- CRLF input is normalised to LF output; empty input yields an
  empty output; a header-only file yields just the header.

`main.py` is the judged-text entrypoint: it writes the same program
to `/output/entry.txt` (789 characters, inside the 1000 limit).
