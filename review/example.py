"""Check the separate fictional ILOP responses without placing an order."""
from pathlib import Path
import json

def interpret(row):
    if row.get('executed') is None:
        return 'reconcile'
    if row.get('error', {}).get('code') == 'APPROVAL_BINDING_CHANGED':
        if row['charged'] is False and row['executed'] is False:
            return 'review again'
    if row.get('replayed') is True and row['charged'] is True and row['executed'] is False:
        return 'inspect existing job'
    return 'review evidence'

for name, expected in [('authorize-binding-changed', 'review again'),
                       ('authorize-replayed', 'inspect existing job'),
                       ('outcome-uncertain', 'reconcile')]:
    path = Path(__file__).resolve().parents[1] / 'examples' / (name+'.json')
    row = json.loads(path.read_bytes())
    actual = interpret(row)
    if actual != expected or (expected == 'reconcile' and row['executed'] is not None):
        raise ValueError(name)
    print(name, '→', actual)
