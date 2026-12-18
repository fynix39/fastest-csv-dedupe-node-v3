import os

# The judged artifact: a Node program (main.mjs) that deduplicates CSV
# rows in one scan of the input text. Kept verbatim so entry.txt is
# exactly the program the judge reads.
PROGRAM = r"""import{readdirSync,readFileSync,writeFileSync}from'node:fs';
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
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(PROGRAM)
os.chmod(path, 0o644)
