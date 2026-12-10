#!/usr/bin/env python3
"""Build and qualify original Open Adventure; replay a private command ledger to one input boundary."""
import argparse, json, os, re, subprocess, sys, tempfile
from pathlib import Path
from build_chat import read_source

SHIM = r'''#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
char *readline(const char *prompt) {
    char *line = NULL; size_t cap = 0;
    if (isatty(0)) { fputs(prompt, stdout); fflush(stdout); }
    if (getline(&line, &cap, stdin) < 0) {
        free(line);
        if (getenv("AICCM_WAIT")) { fflush(stdout); exit(77); }
        return NULL;
    }
    line[strcspn(line,"\n")] = 0; return line;
}
void add_history(const char *s) { (void)s; }
'''

def build(source, dest):
    dest.mkdir(parents=True, exist_ok=True)
    for name, raw in read_source(source).items():
        p = dest / ('templates' if name.endswith('.tpl') else '.') / name
        p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(raw)
    init = dest / 'init.c'
    s = init.read_text(); old = 'int seedval = (int)rand();'
    if s.count(old) != 1: raise ValueError('Unexpected seed initialization')
    init.write_text(s.replace(old, 'int seedval = getenv("AICCM_SEED") ? (int)strtol(getenv("AICCM_SEED"), NULL, 10) : (int)rand();'))
    header = dest / 'compat/editline/readline.h'; header.parent.mkdir(parents=True, exist_ok=True)
    header.write_text('char *readline(const char *);\nvoid add_history(const char *);\n')
    (dest / 'aiccm_io.c').write_text(SHIM)
    subprocess.run([sys.executable, 'make_dungeon.py'], cwd=dest, check=True)
    subprocess.run([os.environ.get('CC','cc'), '-std=c99','-D_DEFAULT_SOURCE','-DVERSION="1.22"','-Icompat','-O2','-o','advent', 'main.c','init.c','actions.c','score.c','misc.c','saveresume.c','dungeon.c','aiccm_io.c'], cwd=dest, check=True)

def run(binary, lines, seed, waiting=True):
    env = dict(os.environ, AICCM_SEED=str(seed))
    if waiting: env['AICCM_WAIT']='1'
    else: env.pop('AICCM_WAIT',None)
    with tempfile.TemporaryDirectory(prefix='aiccm-replay-') as d:
        p = subprocess.run([str(binary.resolve())], input=''.join(x+'\n' for x in lines), text=True, capture_output=True, cwd=d, env=env, timeout=30)
    if p.returncode not in ((0,77) if waiting else (0,)) or p.stderr:
        raise RuntimeError(f'Engine failure {p.returncode}: {p.stderr}')
    return p.stdout, p.returncode == 0

def check(binary, tests):
    # Only independently runnable fixtures without external save files or CLI options.
    passed, failed, skipped = [], [], []
    for log in sorted(tests.glob('*.log')):
        raw = log.read_text(); expected = log.with_suffix('.chk')
        if not expected.exists() or '#options:' in raw or re.search(r'(?im)^\s*(?:save|suspend|resume|restore)\b',raw) or not re.search(r'(?im)^seed\s+[-+]?\d+',raw):
            skipped.append(log.stem); continue
        try:
            actual, _ = run(binary, raw.splitlines(), 1977, False)
            (passed if actual == expected.read_text() else failed).append(log.stem)
        except (RuntimeError, subprocess.TimeoutExpired): failed.append(log.stem)
    print(json.dumps(dict(passed=passed, failed=failed, skipped=skipped), indent=2))
    if failed or 'win430' not in passed: raise SystemExit(1)

def play(binary, session, command, start, seed):
    if start:
        if session.exists(): raise ValueError('Session already exists')
        if command is not None: raise ValueError('Start without a command')
        if not -(2**31) <= seed < 2**31: raise ValueError('Seed outside signed 32-bit range')
        history=[]; previous=''
    else:
        state=json.loads(session.read_text()); seed=state['seed']; history=state['history']
        previous, terminal=run(binary, history, seed)
        if terminal: raise ValueError('Session is terminal')
        if command is None or '\n' in command or '\r' in command or '\x00' in command: raise ValueError('Exactly one input line required')
        # File I/O is intentionally unavailable through this untrusted chat adapter.
        # Source CLI and native tests support it; aliases are 5-character matched.
        if any(w.lower()[:5] in {'save','suspe','pause','resum','resta'} for w in command.split()):
            raise ValueError('Save/resume disabled in replay adapter; use native CLI for source file I/O')
        history.append(command)
    output, terminal=run(binary, history, seed)
    if not output.startswith(previous): raise RuntimeError('Replay prefix diverged; no commit')
    session.parent.mkdir(parents=True, exist_ok=True)
    tmp=session.with_suffix(session.suffix+'.tmp'); tmp.write_text(json.dumps(dict(seed=seed,history=history,terminal=terminal))); tmp.replace(session)
    print(output[len(previous):], end='')
    if not terminal: print('> ', end='')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='mode',required=True)
    b=sub.add_parser('build'); b.add_argument('source',type=Path); b.add_argument('dest',type=Path)
    c=sub.add_parser('check'); c.add_argument('binary',type=Path); c.add_argument('tests',type=Path)
    t=sub.add_parser('turn'); t.add_argument('binary',type=Path); t.add_argument('session',type=Path); t.add_argument('command',nargs='?'); t.add_argument('--start',action='store_true'); t.add_argument('--seed',type=int,default=1977)
    a=p.parse_args()
    if a.mode=='build': build(a.source,a.dest)
    elif a.mode=='check': check(a.binary,a.tests)
    else: play(a.binary,a.session,a.command,a.start,a.seed)
