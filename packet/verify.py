#!/usr/bin/env python3
"""Offline, bounded verification of this manuscript packet (Python stdlib only)."""
import sys
sys.dont_write_bytecode = True
import argparse
from collections import Counter, deque
import hashlib
import itertools
import json
import math
from pathlib import Path, PurePosixPath
import platform
import re
import time

ROOT = Path(__file__).resolve().parent


def need(ok, message):
    if not ok:
        raise ValueError(message)


def load(path, root=ROOT):
    return json.loads((root / path).read_text(encoding='utf-8'))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def safe_file(name, root=ROOT):
    rel = PurePosixPath(name)
    need(not rel.is_absolute() and '..' not in rel.parts and str(rel) == name,
         'Unsafe relative path: ' + name)
    path = root.joinpath(*rel.parts)
    need(path.is_file() and not path.is_symlink(), 'Missing file or symlink: ' + name)
    need(root.resolve() in path.resolve().parents, 'Escaping path: ' + name)
    return path


def check_manifest(root=ROOT):
    manifest = load('MANIFEST.json', root)
    need(manifest['algorithm'] == 'sha256', 'Unsupported manifest algorithm')
    names = set()
    for row in manifest['files']:
        name = row['path']
        need(name not in names and name != 'MANIFEST.json', 'Duplicate/self manifest entry')
        names.add(name)
        data = safe_file(name, root).read_bytes()
        need(len(data) == row['size'] and digest(data) == row['sha256'],
             'Manifest mismatch: ' + name)
    actual = set()
    for path in root.rglob('*'):
        rel = path.relative_to(root)
        if '.git' in rel.parts:
            continue
        need('__pycache__' not in rel.parts, 'Unexpected bytecode directory')
        need(not path.is_symlink(), 'Unexpected symlink: ' + rel.as_posix())
        if path.is_file() and rel.as_posix() != 'MANIFEST.json':
            actual.add(rel.as_posix())
    need(actual == names, 'Unlisted or missing packet files')
    return len(names)


def check_sources():
    pins = load('INPUTS.json')
    for row in pins.values():
        data = safe_file(row['snapshot']).read_bytes()
        need(len(data) == row['bytes'] and digest(data) == row['sha256'], 'Frozen source mismatch')
    mapping = load('TECHNICAL-SOURCE-MAP.json')
    expected = [p['id'] for p in load('inputs/frozen/next21/CONDITIONS.json')['predicates']]
    need([p['id'] for p in mapping['predicates']] == expected and len(expected) == 46,
         'Predicate correspondence mismatch')
    locators = 0
    for pred in mapping['predicates']:
        for source in pred['sources']:
            need(digest(safe_file(source['snapshot']).read_bytes()) == source['sha256'],
                 'Predicate source hash mismatch')
        for source in pred['proof_section_locators']:
            data = safe_file(source['snapshot']).read_bytes()
            need(digest(data) == source['sha256'], 'Section source mismatch')
            text = data.decode('utf-8')
            for section in source['sections']:
                need('## ' + section in text, 'Missing source section')
            locators += 1
    for target in re.findall(r'\]\(([^)]+)\)', (ROOT / 'TECHNICAL-SUPPLEMENT.md').read_text(encoding='utf-8')):
        safe_file(target)
    need(locators == 7, 'Expected seven section-locator sets')
    for name in ('paper.tex','catalogue.tex','dependencies.tex'):
        need('TECHNICAL-SUPPLEMENT.md' in (ROOT / name).read_text(encoding='utf-8'), 'PDF source lacks supplement entry')
    return {'frozen_sources':len(pins), 'predicates':46, 'section_locator_sets':locators}


def check_core_row(row):
    need(row['complete'] is True, 'Incomplete saved enumeration')
    need(row['cores'] == row['expected'], 'Saved core count mismatch')
    need(row['K4'] + row['K5'] + row['J_E'] + row['survivors'] == row['cores'],
         'Saved classification sum mismatch')


def forward_saved_word(a, m, word):
    # The inherited large-run records use 0 for star and 1..m for the b-cycle.
    image = set(range(m+1))
    for letter in word:
        need(letter in 'ab', 'Invalid saved word')
        image = {a[q] for q in image} if letter == 'a' else {0 if q == 0 else q % m + 1 for q in image}
    return 0 not in image


def check_saved_tables():
    base = 'inputs/frozen/'
    full = load(base+'next22/results/exhaustive-aggregate.json')
    need(len(full['parameters']) == 7 and full['maps'] == 1520830080, 'Wrong saved finite domain')
    table_rows = []
    for row in full['parameters']:
        need(row['maps'] == math.factorial(row['m']-1), 'Saved labelled-map count')
        histogram = {int(k):v for k,v in row['histogram'].items()}
        need(sum(histogram.values()) == row['maps'] and max(histogram) == row['maximum'],
             'Saved histogram mismatch')
        need(row['maximum'] <= 2*row['m'], 'Saved length exceeds bound')
        need(len(row['maximum_word']) == row['maximum'], 'Saved witness length')
        need(forward_saved_word(row['maximum_a'],row['m'],row['maximum_word']), 'Saved witness fails')
        table_rows.append([row[k] for k in ('m','r','l','L','e','maps','maximum')])
    need(sum(row['maps'] for row in full['parameters']) == full['maps'], 'Saved total mismatch')
    totals = {}
    for m, expected in ((14,329883840),(15,4516752240)):
        rows = load(base+f'next25/results/core-m{m}.json')['parameters']
        for row in rows:
            check_core_row(row)
            need(row['cores'] == math.factorial(m-1)//math.factorial(row['e']), 'Core factorial count')
            vals = [row[k] for k in ('r','l','L','e','cores','K4','K5','J_E')]
            if m == 15:
                vals.append(row['survivors'])
            table_rows.append(vals)
        totals[str(m)] = sum(row['cores'] for row in rows)
        need(totals[str(m)] == expected, 'Saved core total mismatch')
        need(sum(row['survivors'] for row in rows) == (m == 15), 'Saved survivor count mismatch')
    row = load(base+'next25/results/numeric-m28.json')
    check_core_row(row)
    need(row['cores'] == row['K4'] == 6*math.prod(range(12,19)) == 962357760,
         'Saved numerical core count mismatch')
    need(row['survivors'] == 0, 'Saved numerical survivor')
    tex_rows = []
    for line in (ROOT/'finite.tex').read_text(encoding='utf-8').splitlines():
        if re.match(r'^\d+&',line):
            tex_rows.append([int(s.replace(',','')) for s in line.split('\\\\')[0].split('&')])
    need(tex_rows == table_rows, 'Manuscript finite table transcription mismatch')
    return {'table_rows':len(table_rows), 'saved_maps':full['maps'],
            'saved_core_totals':totals,'saved_numeric_cores':row['cores'],
            'heavy_enumerations_rerun':False,'saved_maximum_words_replayed':7}


def shortest_forward(a, m, deadline):
    # Here star=m and the b-cycle is 0..m-1, matching the small reference.
    star = 1 << m
    mask = star - 1
    full = (1 << (m+1)) - 1
    images = [0] * (full+1)
    for s in range(1, full+1):
        bit = s & -s
        images[s] = images[s ^ bit] | (1 << a[bit.bit_length()-1])
    queue = deque([(full,0)])
    seen = {full}
    while queue:
        need(time.monotonic() <= deadline, 'Verification time budget exhausted')
        s,d = queue.popleft()
        if not s & star:
            return d
        rotated = (((s & mask) << 1) & mask) | ((s >> (m-1)) & 1) | (s & star)
        for nxt in (images[s],rotated):
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt,d+1))
    return None


def compare_small(actual, expected):
    for key in ('m','maps_mod_rotation','branches','max_avoid_length','bound','histogram'):
        need(actual[key] == expected[key], 'Small-domain mismatch: ' + key)


def replay_small(deadline):
    reference = load('data/small-reference.json')
    results = []
    for m in range(6,9):
        count = 0
        worst = -1
        hist = Counter()
        branches = Counter()
        expected_count = 0
        for short in range(1,m):
            for long in range(max(2,short),m):
                e = m-1-short-long
                if e < 2:
                    continue
                expected_count += math.factorial(m-1)//(2 if short == long else 1)
                for seq in itertools.permutations(range(1,m),short+long):
                    u,v = seq[:short],seq[short:]
                    if short == long and u > v:
                        continue
                    E = tuple(q for q in range(1,m) if q not in seq)
                    for sigma in itertools.permutations(E):
                        a = [None]*(m+1)
                        a[m],a[0] = 0,m
                        for chain in (u,v):
                            for x,y in zip(chain,chain[1:]+(m,)):
                                a[x] = y
                        for x,y in zip(E,sigma):
                            a[x] = y
                        need(len(set(a)) == m-1 and a.count(m) == 3, 'Generated map outside rank/fibre scope')
                        dist = shortest_forward(a,m,deadline)
                        need(dist is not None and dist <= 2*m, 'Small-domain counterexample')
                        count += 1
                        hist[str(dist)] += 1
                        branches['O1' if short == 1 else 'O2'] += 1
                        worst = max(worst,dist)
        need(count == expected_count, 'Small labelled-map coverage count mismatch')
        result = {'m':m,'maps_mod_rotation':count,'branches':dict(branches),
                  'max_avoid_length':worst,'bound':2*m,'histogram':dict(hist)}
        compare_small(result,reference['results'][m-6])
        results.append(result)
    need(sum(x['maps_mod_rotation'] for x in results) == reference['total'] == 24600, 'Small total mismatch')
    need(shortest_forward(list(range(7)),6,deadline) is None, 'Identity-a negative control failed')
    # Compare a deliberately damaged reference in memory, without editing any file.
    damaged = dict(reference['results'][0]); damaged['max_avoid_length'] += 1
    try:
        compare_small(results[0],damaged)
    except ValueError:
        pass
    else:
        raise ValueError('Damaged-reference negative control was accepted')
    damaged_core = dict(load('inputs/frozen/next25/results/core-m14.json')['parameters'][0])
    damaged_core['K4'] -= 1
    try:
        check_core_row(damaged_core)
    except ValueError:
        pass
    else:
        raise ValueError('Damaged-table negative control was accepted')
    return {'maps':24600,'rows':results,'negative_controls':['identity-a is unavoidably star-preserving',
            'damaged small reference rejected','damaged saved classification sum rejected'],
            'scope':'m=6..8 only; every E permutation; no synchronization filter; no late-O2-branch coverage claim'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget-seconds',type=float,default=60.0)
    parser.add_argument('--manifest-only',action='store_true')
    parser.add_argument('--output',help='Write a new receipt outside the packet; default stdout only')
    args = parser.parse_args()
    need(0 < args.budget_seconds <= 600, 'Budget must be in (0,600] seconds')
    output = None
    if args.output:
        output = Path(args.output).resolve()
        need(not output.exists() and output != ROOT and ROOT not in output.parents,
             'Receipt must be new and outside the sealed packet')
    start = time.monotonic()
    result = {'status':'PASS','python':platform.python_version(),'platform':platform.platform(),
              'packet_version':'1.0.0','network_used':False,'heavy_enumerations_rerun':False,
              'manifest_files':check_manifest()}
    if not args.manifest_only:
        result['sources'] = check_sources()
        result['saved_tables'] = check_saved_tables()
        result['small_replay'] = replay_small(start+args.budget_seconds)
    need(check_manifest() == result['manifest_files'], 'Packet changed during verification')
    result['wall_seconds'] = time.monotonic()-start
    text = json.dumps(result,indent=2,sort_keys=True)+'\n'
    if output:
        output.write_text(text,encoding='utf-8')
    print(text,end='')


if __name__ == '__main__':
    try:
        main()
    except (ValueError,KeyError,TypeError,FileNotFoundError,json.JSONDecodeError) as exc:
        print('FAIL: '+str(exc),file=sys.stderr)
        sys.exit(1)
