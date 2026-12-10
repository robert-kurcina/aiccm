#!/usr/bin/env python3
"""Developer-only compare extracted travel tables to the generated, compiled C data."""
import argparse,json,os,subprocess,sys,tarfile,tempfile
from pathlib import Path
from derive_tables import derive
PROGRAM=r'''#include "dungeon.h"
int main(void) {
 for(int i=0;i<NTRAVEL;i++)
  printf("T %ld %ld %ld %ld %d %ld %d %d\n",travel[i].motion,travel[i].condtype,travel[i].condarg1,travel[i].condarg2,travel[i].desttype,travel[i].destval,travel[i].nodwarves,travel[i].stop);
 for(int i=0;i<NLOCATIONS;i++){
  long c=conditions[i];
  if(i && locations[i].description.big && tkey[i] && travel[tkey[i]].motion==HERE)c|=1<<COND_FORCED;
  printf("L %ld %ld\n",tkey[i],c);
 }
 return 0;
}'''
def verify(archive):
    tables=derive(archive)
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp);(p/'templates').mkdir()
        with tarfile.open(archive,'r:*') as t:
            for name in ('adventure.yaml','make_dungeon.py','dungeon.c.tpl','dungeon.h.tpl'):
                dest=p/('templates' if name.endswith('.tpl') else '.')/name
                dest.write_bytes(t.extractfile('advent-1.22/'+name).read())
        subprocess.run([sys.executable,'make_dungeon.py'],cwd=p,check=True)
        (p/'check.c').write_text(PROGRAM)
        subprocess.run([os.environ.get('CC','cc'),'-I.','dungeon.c','check.c','-o','check'],cwd=p,check=True)
        lines=subprocess.check_output([str(p/'check')],cwd=p,text=True).splitlines()
    rows=[];locs=[]
    for line in lines:
        k,*v=line.split()
        (rows if k=='T' else locs).append(list(map(int,v)))
    conds=['cond_goto','cond_pct','cond_carry','cond_with','cond_not']
    dests=['dest_goto','dest_special','dest_speak']
    expected=[[v if j not in (1,4) or isinstance(v,int) else (conds if j==1 else dests).index(v) for j,v in enumerate(row)] for row in tables['travel_rows']]
    if rows!=expected or locs!=list(map(list,zip(tables['tkey'],tables['conditions']))):
        raise SystemExit('Compiled source data diverges')
    print(json.dumps({'travel_rows_exact':len(rows),'location_indices_and_masks_exact':len(locs),'qualification':'Data extraction only; not LLM gameplay parity'},indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('archive',type=Path);a=p.parse_args();verify(a.archive)
