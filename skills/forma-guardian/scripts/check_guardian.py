#!/usr/bin/env python3
"""Check a Forma workflow record, not editorial quality or actual model obedience."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(record, project, skills_root, stage='deliver'):
    errors = []
    def need(condition, message):
        if not condition:
            errors.append(message)
        return condition
    def text(value):
        return isinstance(value, str) and bool(value.strip())
    def rows(value, label, required=False):
        if not need(isinstance(value, list), label + ': expected a list'):
            return []
        if required:
            need(bool(value), label + ': empty')
        result = []
        for row in value:
            if need(isinstance(row, dict), label + ': expected object entries'):
                result.append(row)
        return result
    def evidence(items, label):
        for item in rows(items, label + ' evidence', True):
            name = item.get('path')
            if not need(text(name), label + ': missing evidence path'):
                continue
            path = (project / name).resolve()
            if not need(not Path(name).is_absolute() and path.is_relative_to(project.resolve()), label + ': evidence must be project-relative'):
                continue
            if not need(path.is_file() and path.stat().st_size > 0, label + ': missing/empty evidence ' + name):
                continue
            need(digest(path) == item.get('sha256'), label + ': stale evidence ' + name)
            need(text(item.get('what')), label + ': describe what evidence establishes')
    if not isinstance(record, dict):
        return ['Record must be an object']
    need(text(record.get('task')), 'Missing active task')
    loaded = set()
    for row in rows(record.get('skills'), 'skills', True):
        name = row.get('name')
        if not need(isinstance(name, str) and re.fullmatch(r'forma(?:-[a-z0-9]+)*', name), 'Invalid skill name'):
            continue
        need(name not in loaded, 'Duplicate skill: ' + name)
        loaded.add(name)
        path = skills_root / name / 'SKILL.md'
        if need(path.is_file(), 'Unavailable skill: ' + name):
            need(digest(path) == row.get('sha256'), 'Instruction changed or not recorded as read: ' + name)
        need(text(row.get('application')), 'Missing concrete application: ' + name)
    need('forma-guardian' in loaded, 'Guardian instruction read is not recorded')
    ids = set()
    for row in rows(record.get('requirements'), 'requirements', True):
        label = row.get('id')
        if not need(text(label), 'Requirement missing id'):
            label = '<unnamed>'
        need(label not in ids, 'Duplicate requirement: ' + label)
        ids.add(label)
        need(text(row.get('request')), label + ': missing user requirement')
        owners = row.get('skills')
        if need(isinstance(owners, list) and bool(owners), label + ': missing owning skills'):
            for name in owners:
                need(isinstance(name, str) and name in loaded, label + ': owning skill was not read: ' + str(name))
            need(any(isinstance(n, str) and n not in ('forma', 'forma-guardian') for n in owners), label + ': needs a craft owner beyond routing/guarding')
        state = row.get('state')
        need(state in ('pending', 'blocked', 'done'), label + ': invalid state')
        if stage == 'deliver':
            need(state == 'done', label + ': required work is ' + str(state))
        if state == 'done':
            evidence(row.get('evidence'), label)
    findings_seen = set()
    for row in rows(record.get('findings'), 'findings'):
        label = row.get('id')
        if not need(text(label), 'Finding missing id'):
            label = '<unnamed finding>'
        need(label not in findings_seen, 'Duplicate finding: ' + label)
        findings_seen.add(label)
        need(text(row.get('issue')), label + ': missing finding description')
        state = row.get('state')
        need(state in ('open', 'resolved'), label + ': invalid finding state')
        if stage == 'deliver':
            need(state == 'resolved', label + ': unresolved finding')
        if state == 'resolved':
            need(text(row.get('repair')), label + ': missing repair')
            evidence(row.get('evidence'), label)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('record', type=Path)
    parser.add_argument('--project', type=Path, required=True)
    parser.add_argument('--skills-root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--stage', choices=['plan', 'deliver'], default='deliver')
    args = parser.parse_args()
    try:
        errors = check(json.loads(args.record.read_text()), args.project, args.skills_root, args.stage)
    except (OSError, ValueError, TypeError) as exc:
        errors = ['Cannot validate record: ' + str(exc)]
    print(json.dumps({'record_check': 'fail' if errors else 'pass', 'stage': args.stage,
                      'errors': errors, 'limit': 'Checks recorded coverage, freshness and evidence files; not semantic completeness, editorial quality or actual skill obedience.'}, indent=2))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
