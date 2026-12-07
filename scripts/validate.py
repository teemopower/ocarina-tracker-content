#!/usr/bin/env python3
"""Check the checklist content the same way the app does before it accepts an update.

Run from the repo root:  python3 scripts/validate.py
Exit code 0 = safe to publish. Any problem prints a line and exits 1.

Mirrors src/content/remoteContent.ts in the app (ocarina-tracker):
- manifest: version positive int, updatedAt, totalItems, lists[] with id/title/file/count, hall entry
- list files: id, title, subtitle, icon, non-empty items; ids match manifest; counts match
- items: id, title, region, hint non-empty; era child|adult|both; needs/remakeNote strings; nightOnly bool
- hall: bosses (id, name, location, hint, era), enemies, trials; counts match
- total items == totalItems; every id unique across the whole checklist
- watchouts.json (if listed): notes[] with id/title/body
Extra rule for phones still on Android 1.1.0: list icons must be one of the original 8.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGINAL_ICONS = {'skull', 'heart', 'flask', 'smile', 'route', 'sparkles', 'swords', 'flame'}
ERAS = {'child', 'adult', 'both'}
problems = []


def load(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
        return json.load(f)


def nonempty(v):
    return isinstance(v, str) and v.strip() != ''


def check_item(item, ctx):
    if not isinstance(item, dict):
        problems.append(f'{ctx}: item is not an object')
        return None
    iid = item.get('id')
    for key in ('id', 'title', 'region', 'hint'):
        if not nonempty(item.get(key)):
            problems.append(f'{ctx} ({iid}): {key} is missing')
    if item.get('era') not in ERAS:
        problems.append(f'{ctx} ({iid}): era must be child, adult, or both')
    for key in ('needs', 'remakeNote'):
        if key in item and not isinstance(item[key], str):
            problems.append(f'{ctx} ({iid}): {key} must be a string')
    if 'nightOnly' in item and not isinstance(item['nightOnly'], bool):
        problems.append(f'{ctx} ({iid}): nightOnly must be true/false')
    return iid


def main():
    m = load('content/manifest.json')
    if not (isinstance(m.get('version'), int) and m['version'] > 0):
        problems.append('manifest: version must be a positive integer')
    if not nonempty(m.get('updatedAt')):
        problems.append('manifest: updatedAt is missing')
    ids = []
    total = 0
    for entry in m.get('lists', []):
        lst = load(entry['file'])
        if lst.get('id') != entry.get('id'):
            problems.append(f"{entry['file']}: id {lst.get('id')} does not match manifest {entry.get('id')}")
        for key in ('id', 'title', 'subtitle'):
            if not nonempty(lst.get(key)):
                problems.append(f"{entry['file']}: {key} is missing")
        if lst.get('icon') not in ORIGINAL_ICONS:
            problems.append(f"{entry['file']}: icon '{lst.get('icon')}' isn't one of the original 8 (older Android phones would reject the update)")
        items = lst.get('items') or []
        if len(items) != entry.get('count'):
            problems.append(f"{entry['file']}: has {len(items)} items, manifest count says {entry.get('count')}")
        for it in items:
            ids.append(check_item(it, entry['file']))
        total += len(items)
    hall_entry = m['hall']
    hall = load(hall_entry['file'])
    for b in hall.get('bosses', []):
        for key in ('id', 'name', 'location', 'hint'):
            if not nonempty(b.get(key)):
                problems.append(f"hall boss ({b.get('id')}): {key} is missing")
        if b.get('era') not in ERAS:
            problems.append(f"hall boss ({b.get('id')}): era must be child, adult, or both")
        ids.append(b.get('id'))
    for key in ('enemies', 'trials'):
        for it in hall.get(key, []):
            ids.append(check_item(it, f'hall {key}'))
    counts = {k: len(hall.get(k, [])) for k in ('bosses', 'enemies', 'trials')}
    for k, n in counts.items():
        if hall_entry.get(k) != n:
            problems.append(f'hall: {n} {k}, manifest says {hall_entry.get(k)}')
    if hall_entry.get('count') != sum(counts.values()):
        problems.append('hall: count does not equal bosses + enemies + trials')
    total += sum(counts.values())
    if total != m.get('totalItems'):
        problems.append(f"manifest: totalItems is {m.get('totalItems')} but the files hold {total}")
    seen = set()
    for i in ids:
        if i in seen:
            problems.append(f'duplicate item id {i}')
        seen.add(i)
    if 'watchOuts' in m:
        notes = load(m['watchOuts']['file']).get('notes')
        if not isinstance(notes, list) or not notes:
            problems.append('watchouts: notes must be a non-empty list')
        else:
            for n in notes:
                if not all(nonempty(n.get(k)) for k in ('id', 'title', 'body')):
                    problems.append(f"watchouts: note {n.get('id')} is missing id, title or body")
    if problems:
        print('NOT SAFE TO PUBLISH:')
        for p in problems:
            print(' -', p)
        sys.exit(1)
    print(f"OK: version {m['version']}, {total} items in {len(m['lists'])} lists + hall, ids unique")


if __name__ == '__main__':
    main()
