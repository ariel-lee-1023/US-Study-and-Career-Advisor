#!/usr/bin/env python3
"""Validate this repository's established integrated advisor and individual book modules.
Usage: python3 fidelity-ledger/check_module_layout.py REPOSITORY --metatool BOOKS_REPO
This checks structure, not behavioral quality or source fidelity.
"""
import argparse
import hashlib
import json
import re
import sys
import subprocess
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument('repository', type=Path)
p.add_argument('--metatool', type=Path, required=True)
a = p.parse_args()
sys.path.insert(0, str(a.metatool))
from bookrefs.tokens import estimate_tokens
root = a.repository.resolve()
# In a checkout validate the publication index; unrelated untracked personal files
# belong to the local workspace, not to the distributed skill. Include the two routed additions from the working tree. A staging directory has no such exclusions.
if (root / '.git').exists():
    published = set(subprocess.check_output(['git', '-C', str(root), 'ls-files', '-z']).decode().split('\0')) - {''}
    # Validate explicitly routed local additions without requiring a Git write.
    for added in ('excellent-sheep.md', 'choosing-a-university.md'):
        if (root / 'references' / added).is_file():
            published.add('references/' + added)
else:
    published = {str(f.relative_to(root)) for f in root.rglob('*') if f.is_file() or f.is_symlink()}
errors = []
checks = []
def check(condition, label):
    (checks if condition else errors).append(label)

required = ['SKILL.md', 'README.md', 'AGENTS.md', 'LICENSE', 'NOTICE.md', '.gitignore', 'CHANGELOG.md', 'fidelity-ledger/provenance.md']
for rel in required:
    check((root / rel).is_file(), f'present: {rel}')
core = (root / 'SKILL.md').read_text()
front = re.match(r'^---\n(.*?)\n---\n', core, re.S)
check(front is not None, 'front matter exists')
name = re.search(r'^name: ([a-z0-9-]+)$', front[1], re.M)[1]
check(name == 'first-in-the-family-us-study-and-career-advisor', 'correct renamed slug')
alias = root / '.agents/skills' / name
check(alias.is_symlink() and str(alias.readlink()) == '../..' and alias.resolve() == root, 'one relative discovery alias resolves to canonical root')
check(len(list((root / '.agents/skills').iterdir())) == 1, 'no duplicate discovery entries')
expected = {'calibration.md', 'toolbox.md', 'llm-pathway.md', 'legal-writing.md', 'personal-statements.md', 'humanizer.md', 'institutions.md', 'roles-and-organizations.md', 'recruitment-and-selection.md', 'fit-and-gatekeeping.md', 'career-transition-and-search.md', 'analytic-production.md'}
added_books = {'excellent-sheep.md', 'choosing-a-university.md'}
expected |= added_books
actual = {Path(f).name for f in published if f.startswith('references/') and f.endswith('.md')}
check(actual == expected, 'exactly 14 intended runtime modules; no maintainer or private files')
router = core.split('## Loading depth (host-agent note)')[-1]
for module in sorted(expected):
    check(f'(references/{module})' in router, f'core routes to {module}')
    text = (root / 'references' / module).read_text()
    for term in ['**Sources:**','**Trigger:**','**What this file is:**','Vintage','## Decision rules']:
        check(term in text, f'{module} contains {term}')
    check(not re.search(r'^I (help|am|will|start|ask)\b',text,re.M), f'{module} has no duplicate expert voice')
    check(estimate_tokens(text) <= 8000, f'{module} below 8000-token module ceiling')
body = core[front.end():]
check(estimate_tokens(body) <= 4500, 'core body below 4500-token ceiling')
check('Default language:' in core and 'English' in core and 'explicitly requests' in core, 'core language rule is explicit')
check('Use English' in (root/'AGENTS.md').read_text(), 'project language agrees with core')
for f in [root/'README.md',root/'SKILL.md',root/'AGENTS.md'] + [root/'references'/m for m in sorted(expected)]:
    for link in re.findall(r'(?<!!)\[[^\]]*\]\(([^)]+)\)', f.read_text()):
        target=link.split('#')[0].strip('<>')
        if not target or re.match(r'^[a-zA-Z][\w+.-]*:',target): continue
        check((f.parent/target).exists(), f'local link resolves: {f.relative_to(root)} -> {target}')
readme=(root/'README.md').read_text()
headings=['## How it works','## Use it for','## Installation','## Example requests','## Repository layout','## Sources and their responsibilities','## Coverage and validation','## Limits','## License']
check(all(h in readme for h in headings) and [readme.index(h) for h in headings] == sorted(readme.index(h) for h in headings), 'README section order')
check(readme.split('\n\n')[1].startswith('I help'), 'README first-person introduction immediately below title')
check('25 source entries' in readme and '14 integrated modules' in readme, 'README counts match source/module architecture')
lic=(root/'LICENSE').read_text()
check('Copyright (c) 2026 Ariel Lee' in lic and lic.startswith('MIT License\n'), 'authorship and license title')
check('source books' not in lic.lower(), 'license scope prose stays outside LICENSE')
suite=json.loads((root/'fidelity-ledger/acceptance-suite.json').read_text())
check(len(suite['tasks']) == 17, '17 preserved and supplemental acceptance cases')
for part in ['development','final']:
    check({'apply','inapplicable','disagreement','unsupported'} <= {t['kind'] for t in suite['tasks'] if t['partition']==part},f'{part} covers all required scenario kinds')
# Verify recorded outcomes without requiring them to pass. A later runtime
# can still be checked structurally. Its evidence will be marked historical.
ledger = root / 'fidelity-ledger'
status = json.loads((ledger/'acceptance-status.json').read_text())
def sha(raw):
    return 'sha256:' + hashlib.sha256(raw).hexdigest()
def matches(path, expected):
    return path.is_file() and sha(path.read_bytes()) == expected
suite_hash = sha((ledger/'acceptance-suite.json').read_bytes())
check(status.get('tasks') == len(suite['tasks']) and status.get('suite_hash') == suite_hash,
      'behavioral record identifies the original 17-case suite')
check(status.get('status') == 'completed', 'both partitions have recorded runs')
def runtime_digest():
    paths = ['SKILL.md'] + sorted('references/' + m for m in expected)
    manifest = [[p, sha((root/p).read_bytes())] for p in paths]
    return sha(json.dumps(manifest, ensure_ascii=False, separators=(',', ':')).encode())
current_evidence = runtime_digest() == status.get('content_hash')
conditions = {'baseline', 'core', 'core_references'}
check(set(status.get('partitions', {})) == {'development', 'final'}, 'development and reserved evidence recorded')
check(matches(ledger/'acceptance-first-review.json', status.get('initial_review_hash')), 'first development record retained')
check(matches(ledger/'acceptance-evidence.json.gz', status.get('evidence_hash')), 'sealed run archive matches the recorded digest')
for phase, record in status.get('partitions', {}).items():
    cases = {t['id']: t for t in suite['tasks'] if t['partition'] == phase}
    path = ledger/('acceptance-results.json' if phase == 'development' else 'acceptance-final-results.json')
    check(matches(path, record['results_hash']), f'{phase} responses and judgments match the recorded digest')
    if not path.is_file():
        continue
    results = json.loads(path.read_text())
    check(results.get('phase') == phase and results.get('suite_hash') == suite_hash
          and results.get('content_hash') == status['content_hash']
          and results.get('runner_manifest') == record['prediction_manifest'],
          f'{phase} phase, suite, runtime and prediction identities')
    check(set(results['runs']) == conditions, f'{phase} includes all three conditions')
    for condition, rows in results['runs'].items():
        check(len(rows) == len(cases) and {r['id'] for r in rows} == set(cases),
              f'{phase} {condition} has one record per case')
        scores = 0
        for r in rows:
            t = cases.get(r['id'])
            refs = r['references_loaded']
            check(t and set(r['criteria']) == set(t['criteria'])
                  and all(type(v) is bool for v in r['criteria'].values())
                  and r['answer'].strip() and r['rationale'].strip() and r['fresh_context'] is True,
                  f"{condition} {r['id']} has output and complete criterion grades")
            reported = {s['path'] for event in r['retrievals'] for s in event['spans']}
            allowed = {'references/' + m for m in expected}
            check(set(refs) == reported and reported <= allowed and
                  ((t and (not t['references_required'] or bool(refs))) if condition == 'core_references' else not refs),
                  f"{condition} {r['id']} reports permitted retrievals")
            scores += sum(v is True for v in r['criteria'].values())
        check(scores == record['totals'][condition], f'{phase} {condition} scores reconcile')
    score_path = ledger/('acceptance-report.json' if phase == 'development' else 'acceptance-final-report.json')
    check(matches(score_path, record['report_hash']), f'{phase} report matches the recorded digest')
    if score_path.is_file():
        report = json.loads(score_path.read_text())
        per_task = {key: {} for key in cases}
        for cond, rows in results['runs'].items():
            for r in rows:
                if r['id'] in cases:
                    per_task[r['id']][cond] = sum(r['criteria'].values())
        check(report['per_task'] == per_task and report['totals'] == record['totals']
              and report['passed'] == record['passed'] and len(cases) == record['cases'],
              f'{phase} report agrees with the grades and status')
    if phase == 'final':
        claim_folder = ledger / 'acceptance-runs/final-claims'
        names = {hashlib.sha256(t['group'].encode()).hexdigest() + '.json' for t in cases.values()}
        claims = [json.loads((claim_folder/name).read_text()) for name in names if (claim_folder/name).is_file()]
        check(len(claims) == len(names)
              and all(c['run'] == record['prediction_run'] and c['suite_hash'] == suite_hash
                      and set(c['task_ids']) == set(cases) for c in claims),
              'reserved case groups match the recorded run')

manifest=json.loads((root/'fidelity-ledger/source-manifest.json').read_text())
check(len(manifest['sources'])==11,'11 new source records')
check(all((root/'references'/m).exists() for s in manifest['sources'] for m in s['module']), 'source records point to real modules')
increment = json.loads((root/'fidelity-ledger/source-manifest-2026-12-26.json').read_text())['sources']
check(len(increment) == 2 and {m for s in increment for m in s['module']} == added_books, 'two December sources match their own routed files')
for glob in ['*.pdf','*.epub','full_text.txt','metadata.json','*.docx']:
    check(not any(Path(f).match(glob) for f in published),f'no published raw source or extraction artifacts: {glob}')
files=[root/'SKILL.md']+[root/'references'/m for m in sorted(expected)]
report={'behavioral_evidence_current':current_evidence,'status':'pass' if not errors else 'fail','file_scope':'tracked names with routed December additions in working tree' if (root/'.git').exists() else 'staging directory','checks_passed':len(checks),'errors':errors,'core_body_tokens':estimate_tokens(body),'module_tokens':{f.name:estimate_tokens(f.read_text()) for f in files[1:]},'runtime_sha256':{str(f.relative_to(root)):hashlib.sha256(f.read_bytes()).hexdigest() for f in files},'limitations':['Structural check only; does not establish source completeness or behavioral acceptance.','Generic per-book reference naming is deliberately inapplicable to this existing module architecture.']}
print(json.dumps(report,indent=2))
raise SystemExit(bool(errors))
