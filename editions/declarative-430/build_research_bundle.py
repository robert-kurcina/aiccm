#!/usr/bin/env python3
"""Build a JSON-only research bundle, not a parity release."""
import argparse, hashlib, json, tempfile
from pathlib import Path
from derive_tables import derive, PIN
from extract_configuration import extract

ROOT=Path(__file__).resolve().parent
RULES=('adventure-game-outlay.json','adventure-state-system.json','adventure-action-system.json')
DATA=('adventure-scenario-outlay.json','adventure-initial-state.json')
EDITION='Open Adventure 1.22'
SOURCE_NOTICE = "Source-data notice: The world data is derived from Open Adventure 1.22, copyright (C) Eric S. Raymond <esr@thyrsus.com>, SPDX-License-Identifier: BSD-2-Clause. Adventure originated with Will Crowther and Don Woods. This notice concerns the derived source data and does not grant additional rights in unrelated material.\n\nRedistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:\n\n1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.\n2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.\n\nTHIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS \"AS IS\" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.\n\n"

def build(archive, seed):
    if not -(2**31)<=seed<2**31: raise ValueError('seed must be int32')
    with tempfile.TemporaryDirectory() as tmp:
        scenario, initial=extract(archive, Path(tmp), seed)
    scenario['derived_tables']=derive(archive)
    rules=[json.loads((ROOT/name).read_text()) for name in RULES]
    if any(r.get('edition')!=EDITION or r.get('qualification')!='draft_not_admitted' for r in rules):
        raise ValueError('Unexpected rule edition or admission status')
    coverage=json.loads((ROOT/'coverage-ledger.json').read_text())
    if coverage['source_archive_sha256']!=PIN or coverage['admission']!='experimental_only':
        raise ValueError('Unexpected coverage edition or admission status')
    if {r['id'] for r in rules[0]['rules']}!={f'G{i:02}' for i in range(1,11)}:raise ValueError('Missing game rules')
    if {r['id'] for r in rules[0]['command_machine']['rules']}!={f'P{i:02}' for i in range(1,10)}:raise ValueError('Missing command phases')
    if {r['id'] for r in rules[2]['rules']}!={f'A{i:02}' for i in range(1,13)}:raise ValueError('Missing action families')
    if any(not r.get('ordered_rules') for r in rules[2]['rules']):raise ValueError('Missing ordered action rules')
    sections=dict(zip(RULES+DATA,rules+[scenario,initial]))
    # Research permission only, not an assertion of completed qualification.
    # Apply to emitted copy; canonical rules retain their original status.
    sections[RULES[0]]['experimental_launch']={
        'status':'unqualified_research_only',
        'source_mode':'normal',
        'initialize':'Use initial state exactly once; begin with original novice question.',
        'adjudication':'Interpret these five JSON sections directly; no executable game engine, external sources, walkthrough or test answers. Stop and report a specific failure rather than invent mechanics or restart.',
        'treatment':'Literal source observations for mechanical qualification. Creative GM realization is a separately selected experiment.',
        'state':'Retain complete private logical state, phase and pending continuation. For controlled research, produce state receipts separately from player-facing prose when the facilitator requests them; ordinary player input receives earned observations only.',
        'scope':'This bundle is not approved for parity release. An experimental run must be explicitly requested.'}
    tick=chr(96)*4
    return '# AICCM — Open Adventure 1.22 — EXPERIMENTAL ONLY\n\n'+SOURCE_NOTICE+''.join(
        '## '+name+'\n\n'+tick+'json\n'+json.dumps(value,ensure_ascii=False,separators=(',',':'))+'\n'+tick+'\n\n'
        for name,value in sections.items())

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--seed',type=int,default=1977);p.add_argument('--experimental',action='store_true');p.add_argument('--check',action='store_true')
    a=p.parse_args()
    if not a.experimental:p.error('Parity release not admitted; --experimental is required for research')
    result=build(a.archive,a.seed)
    if a.check:
        if not a.output.is_file() or a.output.read_text()!=result:raise SystemExit('Bundle absent or stale')
    else:a.output.write_text(result,encoding='utf-8')
    print(hashlib.sha256(result.encode()).hexdigest())
