#!/usr/bin/env python3
"""Development-only extraction of source scenario and initialized logical state; not a game engine."""
import argparse, hashlib, json, tarfile
from pathlib import Path
import yaml

PIN = "4a6e99ee53041b61509312b2a9fa7d4fc96c4dec19b5f8c993ec75ead26f9d4d"

def extract(archive, out, seed=1977):
    raw = archive.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PIN:
        raise ValueError("Unreviewed source archive")
    with tarfile.open(archive, "r:*") as t:
        source = t.extractfile("advent-1.22/adventure.yaml").read()
    data = yaml.safe_load(source)
    assert {k:len(v) for k,v in data.items()} == {
        "motions":76,"hints":10,"locations":185,"dwarflocs":6,
        "arbitrary_messages":213,"classes":11,"turn_thresholds":4,
        "objects":70,"obituaries":3,"actions":58}
    # Keep ordered arrays: vocabulary and travel precedence and treasure ID matter.
    scenario = {"edition":"Open Adventure 1.22","archive_sha256":PIN,
        "yaml_sha256":hashlib.sha256(source).hexdigest(),"data":data}
    locs = [name for name,_ in data["locations"]]
    obj = {}
    order = {name:[] for name in locs}
    for i,(name,record) in enumerate(data["objects"]):
        if i == 0: continue
        pos = record.get("locations",["LOC_NOWHERE","LOC_NOWHERE"])
        if isinstance(pos,str):
            pos = [pos,-1 if record.get("immovable") else 0]
        place,fixed = (locs.index(p) if isinstance(p,str) else p for p in pos)
        obj[name] = {"id":i,"place":place,"fixed":fixed,
                     "prop":-1 if record.get("treasure") and record.get("inventory") is not None else 0}
    # init.c inserts both copies of dual objects first, then other objects; prepend in reverse ID.
    for name,r in reversed(list(obj.items())):
        if r["fixed"]>0:
            order[locs[r["fixed"]]].insert(0,{"object":name,"copy":"fixed"})
            if r["place"]>0: order[locs[r["place"]]].insert(0,{"object":name,"copy":"primary"})
    for name,r in reversed(list(obj.items())):
        if r["fixed"]<=0 and r["place"]>0:
            order[locs[r["place"]]].insert(0,{"object":name,"copy":"primary"})
    x=seed%1048576
    draws=[]
    for _ in range(5):
        draws.append(26*x//1048576)
        x=(1093*x+221587)%1048576
    word="".join(chr(65+n) for n in draws)
    word=word[0]+"'"+word[2:]
    state={"edition":"Open Adventure 1.22","revision":0,
           "status":"awaiting_input","pending":{"kind":"novice_instructions","turn_cost":0},
           "seed":seed,"lcg_x":x,"zzword":word,"abbnum":5,"bonus":"none",
           "chloc":locs.index("LOC_MAZEEND12"),"chloc2":locs.index("LOC_DEADEND13"),
           "clock1":30,"clock2":50,"limit":330,"loc":locs.index("LOC_START"),
           "newloc":locs.index("LOC_START"),"oldloc":0,"oldlc2":0,"oldobj":0,
           "conds":2048,"tally":sum(bool(r.get("treasure")) for _,r in data["objects"]),
           "objects":obj,"locs":{n:{"abbrev":0,"object_order":order[n]} for n in locs},
           "dwarves":[{"id":i+1,"loc":locs.index(n),"oldloc":0,"seen":False}
                       for i,n in enumerate(data["dwarflocs"])],
           "hints":[{"id":i+1,"used":False,"lc":0} for i in range(len(data["hints"]))]}
    for key in ("clshnt","closed","closng","lmwarn","novice","panic","wzdark","blooded","seenbigwords"):
        state[key]=False
    for key in ("detail","dflag","dkill","dtotal","foobar","holdng","igo","iwest","knfloc","numdie","saved","thresh","trnluz","turns"):
        state[key]=0
    out.mkdir(parents=True,exist_ok=True)
    for name,value in [("adventure-scenario-outlay.json",scenario),("adventure-initial-state.json",state)]:
        (out/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    return scenario,state

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive",type=Path);p.add_argument("output",type=Path)
    p.add_argument("--seed",type=int,default=1977)
    a=p.parse_args();extract(a.archive,a.output,a.seed)
