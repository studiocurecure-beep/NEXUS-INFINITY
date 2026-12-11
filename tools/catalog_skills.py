from pathlib import Path
import argparse
import json
import sys
ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'SKILLS'

def discover():
    records = []
    for path in sorted(SKILLS.glob('*/SKILL.md')):
        if path.parent.name.casefold() == 'core':
            continue
        text = path.read_text(encoding='utf-8')
        title = next((line[2:].strip() for line in text.splitlines() if line.startswith('# ')), path.parent.name)
        records.append({'id': path.parent.name.upper(), 'name': title, 'path': path.relative_to(ROOT).as_posix(), 'text': text.casefold()})
    return records

def search(records, query=''):
    terms = query.casefold().split()
    return [item for item in records if all(term in (item['id'] + ' ' + item['name'] + ' ' + item['text']) for term in terms)]

def main():
    parser = argparse.ArgumentParser(description='Search NEXUS Skills')
    parser.add_argument('--query', default='')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    records = search(discover(), args.query)
    if args.json:
        print(json.dumps([{k: v for k, v in item.items() if k != 'text'} for item in records], ensure_ascii=False, indent=2))
    else:
        for item in records:
            print(item['id'] + ' | ' + item['name'] + ' | ' + item['path'])
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
