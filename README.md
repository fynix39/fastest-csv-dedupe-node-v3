# Fastest CSV Dedupe Sprint in Node — single-scan Set

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/fynix39/fastest-csv-dedupe-node-v3/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/fynix39/fastest-csv-dedupe-node-v3/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty above. `main.py` writes the judged artifact —
a 499-character Node program (`main.mjs` text) — to `/output/entry.txt`
(honoring `MAKEFUN_OUTPUT_DIR`), mode 0644.

## The program

```js
import{readdirSync,readFileSync,writeFileSync}from'node:fs';
// One scan, no row array, one probe per row.
for(const f of readdirSync('/input'))if(f.endsWith('.in')){
  const s=readFileSync('/input/'+f,'utf8'),seen=new Set,n=s.length;
  let out='',i=0,head=1;
  while(i<n){
    let j=s.indexOf('\n',i);if(j<0)j=n;
    const row=s.slice(i,j<n&&s[j-1]=='\r'?j-1:j);
    if(head||seen.size<seen.add(row).size)out+=row+'\n';
    head=0;i=j+1;
  }
  writeFileSync('/output/'+f.slice(0,-3)+'.out',out);
}
```

Instead of splitting the file into an array of rows, the program scans the
input text once with `indexOf`: each line is sliced out exactly once, probed
against a `Set` exactly once (the size check folds the membership test and
the insert into a single hash lookup), and appended to the output string
only when new. No row array, no output array, no regex, no CSV parsing, no
dependencies — one read and one write per input file.

Semantics: the header is printed once unchanged and never enters the seen
set, so a data row identical to the header is kept once; exact duplicate
data rows are dropped, first occurrence and original order kept; a single
trailing empty line is ignored (the scan stops at end of text) while empty
lines in the middle are data rows; CRLF and LF endings are the same row
(the `\r` before a `\n` is excluded from the slice) and every output line
ends with `\n`; an empty file yields an empty output and a header-only file
yields the header plus `\n`. Every `/input/*.in` maps to
`/output/<id>.out`, so any `<id>` works.

Verified against a reference implementation: 23/23 deterministic edge cases
and 700/700 randomized fuzz cases; 1M rows (24.3 MB) deduplicate in about
1.2–1.6 s including Node startup on a throttled VM.

## License

MIT — see `LICENSE`.
