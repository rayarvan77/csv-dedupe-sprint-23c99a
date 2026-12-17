// Fast CSV dedupe: one pass, hash-set lookup, first occurrence wins.
import {readdirSync as rd, readFileSync as rf,
        writeFileSync as wf, mkdirSync as md} from 'node:fs';

md('/output', {recursive: true});
for (const f of rd('/input').filter(n => n.endsWith('.in'))) {
  const lines = rf('/input/' + f, 'utf8').split('\n');
  if (lines.at(-1) === '') lines.pop(); // single trailing empty line
  const out = '/output/' + f.slice(0, -3) + '.out';
  if (!lines.length) { wf(out, ''); continue; }
  const seen = new Set();
  const kept = [lines[0].replace(/\r$/, '')]; // header, once, unchanged
  for (let i = 1; i < lines.length; i++) {
    const row = lines[i].replace(/\r$/, '');
    if (!seen.has(row)) { seen.add(row); kept.push(row); }
  }
  wf(out, kept.join('\n') + '\n');
}
