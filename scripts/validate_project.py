#!/usr/bin/env python3
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
required = [
    'README.md',
    '.gitignore',
    '.env.example',
    'docker-compose.yml',
    'Makefile',
    'workflows/vector-store-rag-new.json',
    'workflows/vector-store-rag-2.json',
    'workflows/manifest.json',
    'examples/sample_employee_handbook.md',
    'examples/sample_questions.md',
    'docs/architecture.md',
    'docs/flow-guide.md',
]
missing = [p for p in required if not (root / p).exists()]
if missing:
    raise SystemExit('Missing files: ' + ', '.join(missing))

for flow in ['workflows/vector-store-rag-new.json', 'workflows/vector-store-rag-2.json']:
    data = json.loads((root / flow).read_text(encoding='utf-8'))
    if 'data' not in data or 'nodes' not in data['data'] or 'edges' not in data['data']:
        raise SystemExit(f'Invalid Langflow export: {flow}')

blocked_terms = [
    'L' + 'eapFive',
    chr(0x8dc3) + chr(0x6609),
    '广东' + chr(0x8dc3) + chr(0x6609),
    'gho' + '_',
    'sk' + '-',
]
for path in root.rglob('*'):
    if path == Path(__file__).resolve():
        continue
    if path.is_file() and path.suffix.lower() in {'.md', '.json', '.yml', '.yaml', '.example', '.py', '.txt'}:
        text = path.read_text(encoding='utf-8', errors='ignore')
        hits = [term for term in blocked_terms if term in text]
        if hits:
            raise SystemExit(f'Sensitive terms found in {path.relative_to(root)}: {hits}')

print('Project validation passed.')
