from pathlib import Path
import argparse
import json
import sys
ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'SKILLS'
RULES = {
    'roblox': ('roblox',),
    'programming': ('programming', 'python', 'javascript', 'typescript', 'rust', 'java', 'sql', 'code', 'debug', 'testing', 'api', 'backend', 'frontend', 'database', 'software', 'git', 'build', 'cloud'),
    '3d-and-game-development': ('3d', 'game', 'animation', 'rigging', 'spatial'),
    'design-and-user-experience': ('design', 'ux', 'ui', 'accessibility', 'conversational'),
    'research-and-analysis': ('research', 'scientific', 'data', 'financial', 'analytics', 'simulation', 'knowledge', 'retrieval'),
    'ai-and-agents': ('agent', 'memory', 'reasoning', 'understanding', 'multimodal', 'machine-learning', 'computer-vision', 'speech', 'video'),
    'security-and-governance': ('security', 'secure', 'privacy', 'incident', 'governance', 'safety'),
    'writing-and-communication': ('writing', 'documentation', 'localization', 'language', 'communication', 'content'),
}

def infer_category(slug):
    value = slug.casefold()
    for category, words in RULES.items():
        if any(word in value for word in words):
            return category
    return 'general'

def discover_catalog():
    records = []
    for path in sorted(SKILLS.glob('*/SKILL.md')):
        if path.parent.name.casefold() == 'core':
            continue
        try:
            content = path.read_text(encoding='utf-8')
        except (OSError, UnicodeError):
            continue
        slug = path.parent.name
        title = next((line[2:].strip() for line in content.splitlines() if line.startswith('# ')), slug)
        lines = content.splitlines()
        summary = next((line.strip() for line in lines if line.strip() and not line.startswith('#') and not line.startswith('```')), 'No summary declared.')
        records.append({'id': slug.upper(), 'name': title, 'category': infer_category(slug), 'summary': summary, 'path': path.relative_to(ROOT).as_posix(), 'search_text': (slug + ' ' + title + ' ' + content).casefold()})
    return records

def search_catalog(records, query='', category=''):
    terms = query.casefold().split()
    category = category.strip().casefold().replace('_', '-')
    return [item for item in records if (not category or item['category'] == category) and all(term in item['search_text'] for term in terms)]

def public_records(records):
    keys = ('id', 'name', 'category', 'summary', 'path')
    return [{key: item[key] for key in keys} for item in records]

def main():
    parser = argparse.ArgumentParser(description='Discover and search NEXUS Skills')
    parser.add_argument('--query', default='')
    parser.add_argument('--category', default='')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--categories', action='store_true')
    args = parser.parse_args()
    records = discover_catalog()
    if args.categories:
        print('\n'.join(sorted({item['category'] for item in records})))
        return 0
    matches = search_catalog(records, args.query, args.category)
    if args.json:
        print(json.dumps(public_records(matches), ensure_ascii=False, indent=2))
    else:
        for item in matches:
            print(item['id'] + ' | ' + item['category'] + ' | ' + item['summary'] + ' | ' + item['path'])
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
