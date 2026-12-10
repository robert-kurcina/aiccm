#!/usr/bin/env python3
"""Developer-only extended trace; never expose to gameplay roles."""
import argparse, json, os, subprocess, tarfile
from pathlib import Path
from state_oracle import build, capture, replace_once

CALLS={
 'main.c': [('yes_or_no(hints[hint].question,','(aiccm_pending("hint_offer", hint), yes_or_no)(hints[hint].question,'),('yes_or_no(arbitrary_messages[WANT_HINT],','(aiccm_pending("hint_accept", hint), yes_or_no)(arbitrary_messages[WANT_HINT],'),('yes_or_no(query, yes_response,','(aiccm_pending("reincarnation", game.numdie), yes_or_no)(query, yes_response,'),('yes_or_no(arbitrary_messages[WELCOME_YOU],','(aiccm_pending("novice", 0), yes_or_no)(arbitrary_messages[WELCOME_YOU],')],
 'actions.c':[('silent_yes_or_no()', '(aiccm_pending("dragon_attack", 0), silent_yes_or_no)()'),('yes_or_no(arbitrary_messages[REALLY_QUIT],','(aiccm_pending("quit", 0), yes_or_no)(arbitrary_messages[REALLY_QUIT],'),('yes_or_no(arbitrary_messages[CLUE_QUERY],','(aiccm_pending("oyster_clue", 0), yes_or_no)(arbitrary_messages[CLUE_QUERY],')],
}

def extend(dst):
    misc=dst/'misc.c'
    replace_once(misc,'int32_t randrange(int32_t range) {\n\t/* Return a random integer from [0, range). */\n\treturn range * get_next_lcg_value() / LCG_M;\n}', '''int32_t randrange(int32_t range) {
    int32_t old = get_next_lcg_value();
    int32_t result = range * old / LCG_M;
    fprintf(stderr,"{\\\"kind\\\":\\\"draw\\\",\\\"range\\\":%d,\\\"old\\\":%d,\\\"next\\\":%d,\\\"result\\\":%d}\\n",range,old,game.lcg_x,result);
    return result;
}''')
    anchor='// once seed is set, we need to generate the Z'+chr(96)+'ZZZ word'
    replace_once(misc,anchor,'fprintf(stderr,"{\\\"kind\\\":\\\"seed\\\",\\\"seed\\\":%d,\\\"normalized\\\":%d}\\n",seedval,game.lcg_x);\n\t'+anchor)
    replace_once(misc,'void aiccm_trace(const char *kind) {','''void aiccm_pending(const char *tag, int index) {
    fprintf(stderr,"{\\\"kind\\\":\\\"pending\\\",\\\"tag\\\":\\\"%s\\\",\\\"index\\\":%d}\\n",tag,index);
}
void aiccm_trace(const char *kind) {''')
    replace_once(misc,'aiccm_trace("command");','''fprintf(stderr,"{\\\"kind\\\":\\\"cursor\\\",\\\"part\\\":%d,\\\"verb\\\":%d,\\\"obj\\\":%d,\\\"state\\\":%d}\\n",command->part,command->verb,command->obj,command->state);
        aiccm_trace("command");''')
    for name,calls in CALLS.items():
        p=dst/name
        replace_once(p,'#include "advent.h"','#include "advent.h"\nextern void aiccm_pending(const char *, int);')
        for old,new in calls:
            s=p.read_text(); count=s.count(old)
            if count != (2 if 'WELCOME_YOU' in old else 1): raise ValueError((name,old,count))
            p.write_text(s.replace(old,new))
    subprocess.run([os.environ.get('CC','cc'),'-std=c99','-D_DEFAULT_SOURCE','-DVERSION="1.22"','-Icompat','-O2','-o','advent-extended','main.c','init.c','actions.c','score.c','misc.c','saveresume.c','dungeon.c','aiccm_io.c'],cwd=dst,check=True)
    return dst/'advent-extended'

def verify(events):
    x=None; draws=0; seeds=0; boundaries=0; pending={}; cursors=0
    for event in events:
        kind=event['kind']
        if kind=='seed':
            x=event['seed']%1048576; assert x==event['normalized']; seeds+=1
        elif kind=='draw':
            assert x is not None and x==event['old'], event
            assert event['result']==event['range']*x//1048576, event
            x=(1093*x+221587)%1048576; assert x==event['next'],event; draws+=1
        elif kind=='pending': pending[event['tag']]=pending.get(event['tag'],0)+1
        elif kind=='cursor': cursors+=1
        else:
            assert x==event['lcg_x'],event; boundaries+=1
    return dict(draws=draws,seeds=seeds,boundaries=boundaries,pending=pending,cursors=cursors)

def run(archive,out):
    out.mkdir(parents=True,exist_ok=True); dst=out/'build'; plain=build(archive,dst); binary=extend(dst)
    report={}
    with tarfile.open(archive,'r:*') as t:
        for name in ['win430','barehands','lockchain','oilplant','urntest','fillfail','bigfail','reincarnate','hint_grate','eggs_done','vending']:
            commands=t.extractfile(f'advent-1.22/tests/{name}.log').read().decode()
            stdout,old=capture(plain,commands); new_stdout,events=capture(binary,commands)
            assert stdout==new_stdout,name
            states=[e for e in events if e['kind'] not in ('draw','seed','pending','cursor')]
            assert states==old,name
            report[name]=dict(verify(events),transcript_exact=True,boundary_state_exact=True)
            if name=='win430':
                (out/'win430-extended.jsonl').write_text(''.join(json.dumps(e)+'\n' for e in events))
    (out/'extended-report.json').write_text(json.dumps(report,indent=2)+'\n'); print(json.dumps(report,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('output',type=Path);a=p.parse_args();run(a.archive,a.output)
