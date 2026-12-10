#!/usr/bin/env python3
"""Build a self-contained, source-authoritative chat configuration from an extracted 1.22 archive or tar."""
import argparse, hashlib, tarfile
from pathlib import Path

NAMES = ('advent.h','init.c','main.c','actions.c','misc.c','score.c','saveresume.c','adventure.yaml','make_dungeon.py','dungeon.h.tpl','dungeon.c.tpl')

def read_source(source):
    if source.is_dir():
        result = {}
        for name in NAMES:
            p = source / name
            if not p.is_file() and name.endswith('.tpl'):
                p = source / 'templates' / name
            result[name] = p.read_bytes()
        return result
    with tarfile.open(source, 'r:*') as archive:
        result = {}
        for name in NAMES:
            matches = [m for m in archive.getmembers() if m.isfile() and Path(m.name).name == name]
            if len(matches) != 1:
                raise ValueError(f'Expected exactly one source file {name}, found {len(matches)}')
            result[name] = archive.extractfile(matches[0]).read()
        return result

def build(source, guide):
    data = read_source(source)
    tick = chr(96)
    out = [guide.rstrip(), '\n## Source manifest (SHA-256 of original file bytes)\n']
    out += [f'- {tick}{name}{tick}: {tick}{hashlib.sha256(raw).hexdigest()}{tick}' for name, raw in data.items()]
    for name, raw in data.items():
        lang = 'yaml' if name.endswith('.yaml') else 'python' if name.endswith('.py') else 'c'
        out += [f'\n---\n\n## Normative source: {name}\n\n{tick*4}{lang}\n{raw.decode("utf-8").rstrip()}\n{tick*4}']
    return '\n'.join(out) + '\n'

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('--output', type=Path, default=Path('AICCM-430-CHAT.md'))
    p.add_argument('--check', action='store_true')
    args = p.parse_args()
    output = build(args.source, Path(__file__).with_name('llm-guide.md').read_text())
    if args.check:
        if not args.output.is_file() or args.output.read_text() != output:
            raise SystemExit('Chat configuration is stale or absent')
    else:
        args.output.write_text(output)
