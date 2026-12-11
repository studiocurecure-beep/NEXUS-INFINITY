from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'SKILLS'
REQUIRED_GROUPS = {
    'identity': ('purpose', 'mission', 'overview', 'description'),
    'workflow': ('workflow', 'process', 'steps'),
    'safety': ('guardrails', 'safety', 'security', 'constraints'),
    'delivery': ('deliverable', 'output', 'acceptance', 'validation', 'checklist'),
}

def audit_content(content: str) -> list[dict[str, str]]:
    lines = content.splitlines()
    headings = [line.strip().lstrip('#').strip().casefold() for line in lines if line.strip().startswith('#')]
    issues = []
    if not any(line.startswith('# ') for line in lines):
        issues.append({'severity': 'error', 'code': 'missing-title', 'message': 'Skill must contain a level-one title heading; frontmatter before the title is allowed.'})
    words = len(content.split())
    if words < 60:
        issues.append({'severity': 'warning', 'code': 'very-short', 'message': 'Skill has fewer than 60 words; verify that its guidance is complete.'})
    for group, aliases in REQUIRED_GROUPS.items():
        if not any(any(alias in heading for alias in aliases) for heading in headings):
            issues.append({'severity': 'warning', 'code': 'missing-' + group, 'message': 'No recognizable ' + group + ' section was found.'})
    if '```' in content and content.count('```') % 2:
        issues.append({'severity': 'error', 'code': 'unclosed-code-fence', 'message': 'Markdown code fence is not closed.'})
    return issues

def audit_repository():
    results = []
    for path in sorted(SKILLS.glob('*/SKILL.md')):
        if path.parent.name.casefold() == 'core':
            continue
        try:
            content = path.read_text(encoding='utf-8')
        except (OSError, UnicodeError) as exc:
            results.append({'skill': path.parent.name, 'path': path.relative_to(ROOT).as_posix(), 'issues': [{'severity': 'error', 'code': 'read-failure', 'message': str(exc)}]})
            continue
        issues = audit_content(content)
        results.append({'skill': path.parent.name, 'path': path.relative_to(ROOT).as_posix(), 'issues': issues})
    return results

def main():
    parser = argparse.ArgumentParser(description='Audit NEXUS Skill structure and quality signals')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--strict', action='store_true', help='Return failure when warnings are present')
    args = parser.parse_args()
    results = audit_repository()
    errors = sum(issue['severity'] == 'error' for item in results for issue in item['issues'])
    warnings = sum(issue['severity'] == 'warning' for item in results for issue in item['issues'])
    if args.json:
        print(json.dumps({'skills_scanned': len(results), 'errors': errors, 'warnings': warnings, 'results': results}, ensure_ascii=False, indent=2))
    else:
        for item in results:
            for issue in item['issues']:
                print(issue['severity'].upper() + ' ' + item['skill'] + ' [' + issue['code'] + ']: ' + issue['message'])
        print('Skills scanned: ' + str(len(results)) + '; errors: ' + str(errors) + '; warnings: ' + str(warnings))
    return 1 if errors or (args.strict and warnings) else 0

if __name__ == '__main__':
    raise SystemExit(main())
