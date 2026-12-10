#!/usr/bin/env python3
"""Developer-only extraction of normalized tables from the pinned source generator."""
import argparse, hashlib, json, re, tarfile
from pathlib import Path
import yaml
PIN = '4a6e99ee53041b61509312b2a9fa7d4fc96c4dec19b5f8c993ec75ead26f9d4d'

def derive(archive):
    if hashlib.sha256(archive.read_bytes()).hexdigest()!=PIN:
        raise ValueError('Unreviewed source archive')
    with tarfile.open(archive,'r:*') as t:
        read=lambda n:t.extractfile('advent-1.22/'+n).read()
        db=yaml.safe_load(read('adventure.yaml'))
        env={'__name__':'aiccm_source_generator'}
        exec(compile(read('make_dungeon.py'),'pinned make_dungeon.py','exec'),env)
        header=read('dungeon.h.tpl').decode()
    keys={'locnames':'locations','msgnames':'arbitrary_messages','objnames':'objects','motionnames':'motions'}
    env.update(db=db, **{k:[x[0] for x in db[v]] for k,v in keys.items()})
    travel,tkey=env['buildtravel'](db['locations'],db['objects'])
    maps={k:{n:i for i,n in enumerate(env[k])} for k in keys}
    def ident(v,m):
        return v if isinstance(v,int) else maps[m][v]
    rows=[]
    for _,_,motion,cond,arg1,arg2,dest,value,nodwarves,stop in travel[1:]:
        rows.append([ident(motion,'motionnames'),cond,ident(arg1,'objnames'),arg2,dest,ident(value,'msgnames' if dest=='dest_speak' else 'locnames'),nodwarves=='true',stop=='true'])
    bits={k:int(v) for k,v in re.findall(r'^#define COND_(\w+)\s+(\d+)\b',header,re.M)}
    masks=[]
    for i,(_,loc) in enumerate(db['locations']):
        mask=sum(1<<bits[k] for k,v in loc['conditions'].items() if v)
        mask|=sum(1<<bits['H'+h['name']] for h in (loc.get('hints') or []))
        if i and loc['description']['long'] is not None and tkey[i] and rows[tkey[i]-1][0]==maps['motionnames']['HERE']:
            mask|=1<<bits['FORCED']
        masks.append(mask)
    env['get_objects'](db['objects'])
    states={k:int(v) for k,v in re.findall(r'^#define (\w+)\s+(\d+)\b',env['statedefines'],re.M)}
    return {'source_archive_sha256':PIN,'travel_row_columns':['motion','condition','arg1','arg2','destination_type','destination','nodwarves','stop'],'travel_rows':[[0,0,0,0,0,0,False,False]]+rows,'tkey':tkey,'condition_bits':bits,'conditions':masks,'object_state_constants':states,'bird_endstate':len(dict(db['objects'])['BIRD']['sounds'])-1}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('archive',type=Path);p.add_argument('scenario',type=Path);p.add_argument('--check',action='store_true');a=p.parse_args()
    scenario=json.loads(a.scenario.read_text()); tables=derive(a.archive)
    if a.check:
        if scenario.get('derived_tables')!=tables:raise SystemExit('Derived tables absent or stale')
    else:
        scenario['derived_tables']=tables;a.scenario.write_text(json.dumps(scenario,indent=2,ensure_ascii=False)+'\n')
