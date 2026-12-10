#!/usr/bin/env python3
"""Developer-only state oracle. Never load this or its output into gameplay."""
import argparse, hashlib, json, os, subprocess, sys, tarfile, tempfile
from pathlib import Path

PIN = "4a6e99ee53041b61509312b2a9fa7d4fc96c4dec19b5f8c993ec75ead26f9d4d"
SCALARS = ("lcg_x abbnum bonus chloc chloc2 clock1 clock2 clshnt closed closng lmwarn novice panic wzdark blooded conds detail dflag dkill dtotal foobar holdng igo iwest knfloc limit loc newloc numdie oldloc oldlc2 oldobj saved tally thresh seenbigwords trnluz turns").split()
SHIM = r'''#include <stdio.h>
#include <stdlib.h>
#include <string.h>
char *readline(const char *prompt) {
    (void)prompt; char *line = NULL; size_t cap = 0;
    if (getline(&line, &cap, stdin) < 0) { free(line); return NULL; }
    line[strcspn(line,"\n")] = 0; return line;
}
void add_history(const char *s) { (void)s; }
'''

def replace_once(path, old, new):
    s = path.read_text()
    if s.count(old) != 1:
        raise ValueError(f"unexpected source anchor {path.name}: {old}")
    path.write_text(s.replace(old, new))

def build(archive, dst):
    if hashlib.sha256(archive.read_bytes()).hexdigest() != PIN:
        raise ValueError("Unreviewed source archive")
    dst.mkdir(parents=True, exist_ok=False)
    names = "main.c init.c actions.c score.c misc.c saveresume.c advent.h adventure.yaml make_dungeon.py dungeon.h.tpl dungeon.c.tpl".split()
    with tarfile.open(archive, "r:*") as t:
        for name in names:
            dest = dst / ("templates" if name.endswith(".tpl") else ".") / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(t.extractfile("advent-1.22/" + name).read())
    replace_once(dst/"init.c", "int seedval = (int)rand();", 'int seedval = getenv("AICCM_SEED") ? (int)strtol(getenv("AICCM_SEED"), NULL, 10) : (int)rand();')
    compat = dst/"compat/editline/readline.h"
    compat.parent.mkdir(parents=True)
    compat.write_text("char *readline(const char *);\nvoid add_history(const char *);\n")
    (dst/"aiccm_io.c").write_text(SHIM)
    subprocess.run([sys.executable, "make_dungeon.py"], cwd=dst, check=True)
    header = '''\nvoid aiccm_trace(const char *kind) {
    fprintf(stderr, "{\\\"kind\\\":\\\"%s\\\"", kind);
'''
    for k in SCALARS:
        header += f'    fprintf(stderr, ",\\\"{k}\\\":%d", (int)game.{k});\n'
    header += r'''
    fprintf(stderr, ",\"zzword\":\"%s\",\"objects\":[", game.zzword);
    for (int i=0; i<NOBJECTS; i++) {
        fprintf(stderr, "%s[%d,%d,%d]", i?",":"", game.objects[i].place, game.objects[i].fixed, game.objects[i].prop);
    }
    fprintf(stderr, "],\"locs\":[");
    for (int i=0; i<NLOCATIONS; i++) {
        fprintf(stderr, "%s[%d,[",i?",":"",game.locs[i].abbrev);
        int j=game.locs[i].atloc, n=0;
        while(j && n<2*NOBJECTS) { fprintf(stderr,"%s%d",n?",":"",j); j=game.link[j]; n++; }
        if(j) abort();
        fprintf(stderr,"]]");
    }
    fprintf(stderr,"],\"dwarves\":[");
    for(int i=1;i<=NDWARVES;i++) fprintf(stderr,"%s[%d,%d,%d]",i>1?",":"",game.dwarves[i].loc,game.dwarves[i].oldloc,game.dwarves[i].seen);
    fprintf(stderr,"],\"hints\":[");
    for(int i=0;i<NHINTS;i++) fprintf(stderr,"%s[%d,%d]",i?",":"",game.hints[i].used,game.hints[i].lc);
    fprintf(stderr,"]}\n");
}
'''
    misc = dst/"misc.c"
    replace_once(misc, "static void *xcalloc(size_t size) {", header+"\nstatic void *xcalloc(size_t size) {")
    replace_once(misc, "speak(question);\n\n\t\tchar *reply = get_input();", 'speak(question);\n\t\taiccm_trace("yes_no");\n\t\tchar *reply = get_input();')
    replace_once(misc, "bool outcome = false;\n\n\tfor (;;) {\n\t\tchar *reply = get_input();", 'bool outcome = false;\n\n\tfor (;;) {\n\t\taiccm_trace("silent_yes_no");\n\t\tchar *reply = get_input();')
    replace_once(misc, "for (;;) {\n\t\tinput = get_input();\n\t\tif (input == NULL)", 'for (;;) {\n\t\taiccm_trace("command");\n\t\tinput = get_input();\n\t\tif (input == NULL)')
    replace_once(dst/"score.c", "int points = score(mode);", 'extern void aiccm_trace(const char *);\n\taiccm_trace("terminal");\n\tint points = score(mode);')
    subprocess.run([os.environ.get("CC","cc"),"-std=c99","-D_DEFAULT_SOURCE",'-DVERSION="1.22"',"-Icompat","-O2","-o","advent-trace","main.c","init.c","actions.c","score.c","misc.c","saveresume.c","dungeon.c","aiccm_io.c"],cwd=dst,check=True)
    return dst/"advent-trace"

def capture(binary, commands, seed=1977):
    with tempfile.TemporaryDirectory() as tmp:
        p = subprocess.run([str(binary.resolve())],input=commands,text=True,capture_output=True,cwd=tmp,env={**os.environ,"AICCM_SEED":str(seed)},timeout=30,check=True)
    return p.stdout,[json.loads(line) for line in p.stderr.splitlines()]

def verify_initial(trace, scenario, initial):
    expected = {k:int(initial[k]) if isinstance(initial[k],bool) else initial[k] for k in SCALARS}
    expected["bonus"]=("none","splatter","defeat","victory").index(initial["bonus"])
    expected["zzword"]=initial["zzword"]
    names=[n for n,_ in scenario["data"]["locations"]]
    expected["objects"]=[[0,0,0]]+[[r["place"],r["fixed"],r["prop"]] for r in initial["objects"].values()]
    expected["locs"]=[[initial["locs"][n]["abbrev"],[initial["objects"][o["object"]]["id"]+(len(expected["objects"]) if o["copy"]=="fixed" else 0) for o in initial["locs"][n]["object_order"]]] for n in names]
    expected["dwarves"]=[[r["loc"],r["oldloc"],int(r["seen"])] for r in initial["dwarves"]]
    expected["hints"]=[[int(r["used"]),r["lc"]] for r in initial["hints"]]
    return {k:{"expected":v,"actual":trace[k]} for k,v in expected.items() if trace[k]!=v}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive",type=Path); p.add_argument("generated",type=Path); p.add_argument("output",type=Path)
    a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    binary=build(a.archive,a.output/"trace-build")
    scenario=json.loads((a.generated/"adventure-scenario-outlay.json").read_text())
    initial=json.loads((a.generated/"adventure-initial-state.json").read_text())
    with tarfile.open(a.archive,"r:*") as t:
        commands=t.extractfile("advent-1.22/tests/win430.log").read().decode()
        expected=t.extractfile("advent-1.22/tests/win430.chk").read().decode()
    stdout,trace=capture(binary,commands)
    (a.output/"win430-state.jsonl").write_text("".join(json.dumps(x,separators=(",",":"))+"\n" for x in trace))
    differences=verify_initial(trace[0],scenario,initial)
    report={"initial_differences":differences,"transcript_exact":stdout==expected,"boundaries":len(trace),"final_turns":trace[-1]["turns"],"final_kind":trace[-1]["kind"],"final_bonus":trace[-1]["bonus"]}
    print(json.dumps(report,indent=2))
    (a.output/"report.json").write_text(json.dumps(report,indent=2)+"\n")
    if differences or not report["transcript_exact"] or trace[-1]["kind"]!="terminal":
        raise SystemExit(1)
