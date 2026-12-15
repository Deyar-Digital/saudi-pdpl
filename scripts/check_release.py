#!/usr/bin/env python3
"""Maintenance checks for the saudi-pdpl plugin. Standard library only.

Run from the repository root:  python3 scripts/check_release.py
Exit code 0 when every check passes, 1 otherwise. Warnings do not fail.

Checks:
  1. Freshness: last_verified in SKILL.md is not more than six months old (warning).
  2. References: every knowledge and references path named in a
     skill file exists.
  3. Modes: every mode file listed in SKILL.md exists, and every mode file is listed.
  4. Closing lines: the English and Arabic disclaimer lines appear in SKILL.md.
  5. Sources: every link in knowledge/SOURCES.md is https and points to an SDAIA host.
  6. Evals: every case has prompt.md with description and expected_outcome, and at
     least one grader; graders have a type.
  7. Versions: plugin.json and marketplace.json carry the same version, and
     CHANGELOG.md has a section for it.
"""
import datetime
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_DIR = os.path.join(ROOT, 'skills', 'pdpl-toolkit')
SDAIA_HOSTS = ('sdaia.gov.sa', 'dgp.sdaia.gov.sa')
CLOSING_EN = "Draft for review by a qualified person. Not legal advice and not SDAIA's position."
CLOSING_AR = 'مسودة تتطلب مراجعة شخص مؤهل. ليست استشارة قانونية ولا تعبّر عن موقف سدايا.'

errors, warnings = [], []


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def check_freshness(skill):
    m = re.search(r'last_verified:\s*"(\d{4}-\d{2}-\d{2})', skill)
    if not m:
        errors.append('SKILL.md: no last_verified date')
        return
    verified = datetime.date.fromisoformat(m.group(1))
    age = (datetime.date.today() - verified).days
    if age > 183:
        warnings.append(f'Sources last verified {verified} ({age} days ago): recheck the official texts')


def check_references():
    for dirpath, _, files in os.walk(SKILL_DIR):
        for f in files:
            if not f.endswith('.md'):
                continue
            p = os.path.join(dirpath, f)
            text = read(p)
            for ref in re.findall(r'`(knowledge/[^`*<>]+?\.md)`', text):
                if not os.path.exists(os.path.join(SKILL_DIR, ref)):
                    errors.append(f'{os.path.relpath(p, ROOT)}: missing {ref}')
            for ref in re.findall(r'`(references/[^`*<>]+?\.md)`', text):
                if not os.path.exists(os.path.join(SKILL_DIR, ref)):
                    errors.append(f'{os.path.relpath(p, ROOT)}: missing {ref}')


def check_modes(skill):
    listed = set(re.findall(r'`references/(mode-[a-z-]+\.md)`', skill))
    present = {f for f in os.listdir(os.path.join(SKILL_DIR, 'references')) if f.startswith('mode-')}
    for f in sorted(present - listed):
        errors.append(f'Mode file not listed in SKILL.md: {f}')
    for f in sorted(listed - present):
        errors.append(f'SKILL.md lists a missing mode file: {f}')


def check_closing(skill):
    for line, name in ((CLOSING_EN, 'English'), (CLOSING_AR, 'Arabic')):
        if line not in skill:
            errors.append(f'SKILL.md: {name} closing line missing or changed')


def check_sources():
    path = os.path.join(SKILL_DIR, 'knowledge', 'SOURCES.md')
    if not os.path.exists(path):
        errors.append('skills/pdpl-toolkit/knowledge/SOURCES.md missing')
        return
    for url in re.findall(r'https?://[^\s)>\]]+', read(path)):
        host = re.sub(r'^https?://', '', url).split('/')[0]
        if not url.startswith('https://'):
            errors.append(f'SOURCES.md: not https: {url}')
        elif not host.endswith(SDAIA_HOSTS):
            warnings.append(f'SOURCES.md: link outside SDAIA: {url}')


def check_evals():
    base = os.path.join(ROOT, 'evals')
    for case in sorted(os.listdir(base)):
        d = os.path.join(base, case)
        if not os.path.isdir(d):
            continue
        prompt = os.path.join(d, 'prompt.md')
        if not os.path.exists(prompt):
            errors.append(f'evals/{case}: no prompt.md')
            continue
        head = read(prompt).split('---')
        meta = head[1] if len(head) > 2 else ''
        for key in ('description:', 'expected_outcome:'):
            if key not in meta:
                errors.append(f'evals/{case}/prompt.md: no {key[:-1]}')
        gdir = os.path.join(d, 'graders')
        graders = [g for g in os.listdir(gdir)] if os.path.isdir(gdir) else []
        if not graders:
            errors.append(f'evals/{case}: no graders')
        for g in graders:
            if not re.search(r'^type:\s*\S+', read(os.path.join(gdir, g)), re.M):
                errors.append(f'evals/{case}/graders/{g}: no type')


def check_versions():
    plugin = json.load(open(os.path.join(ROOT, '.claude-plugin', 'plugin.json'), encoding='utf-8'))
    market = json.load(open(os.path.join(ROOT, '.claude-plugin', 'marketplace.json'), encoding='utf-8'))
    v = plugin['version']
    if any(p.get('version') != v for p in market.get('plugins', [])):
        errors.append(f'marketplace.json version differs from plugin.json ({v})')
    changelog = os.path.join(ROOT, 'CHANGELOG.md')
    if not os.path.exists(changelog) or f'## {v}' not in read(changelog):
        errors.append(f'CHANGELOG.md has no section for {v}')


def main():
    skill = read(os.path.join(SKILL_DIR, 'SKILL.md'))
    check_freshness(skill)
    check_references()
    check_modes(skill)
    check_closing(skill)
    check_sources()
    check_evals()
    check_versions()
    for w in warnings:
        print(f'WARNING {w}')
    for e in errors:
        print(f'ERROR   {e}')
    print(f'{len(errors)} error(s), {len(warnings)} warning(s)')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
