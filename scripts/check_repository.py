"""Check release docs, public data boundaries and every tracked example pack."""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from hospitality_os.core import load_pack

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ('README.md', 'CONTRIBUTING.md', 'SECURITY.md', 'CHANGELOG.md',
            'LICENSE', 'NOTICE', 'SUPPORT.md', 'CODE_OF_CONDUCT.md', 'schemas/pack.schema.json', 'pyproject.toml')
# Construct historical terms without republishing them in this repository.
BANNED = (
    'Damilary ' + 'Cre8tive Concept',
    'Abdulrah' + 'mon',
    'Loud ' + 'Lagos',
    'Loud' + 'OS',
    'loud_' + 'friday',
    'Qui' + 'lox',
    'Za' + 'za',
    'Mon' + 'arch',
    'Van' + 'iti',
    'Club ' + 'DNA',
)
BANNED_REGEX = re.compile(r'(?i)(?<![a-z])' + 'w' + r'\s+' + 'bar' + r'(?![a-z])')
ATTRIBUTION = ('Abdulrahman Damilare Jimoh', '[Veloce Creative](https://github.com/veloce-creative)')
SENSITIVE_NAME = re.compile(
    r'(?i)^(?:\.env(?:\..*)?|(?:auth|credentials[^.]*|[^.]*token[^.]*)\.json'
    r'|.*\.(?:key|pem|pfx|db|sqlite3?|png|jpe?g|webp|mp4|mov))$'
)
LOCAL_PATH = re.compile(r'(?i)' + 'file:' + r'///|[a-z]:[/\\]Users[/\\]')
EMAIL = re.compile(r'(?i)[\w.+%-]+@[a-z\d.-]+\.[a-z]{2,}')
DATE = re.compile(r'\b\d{4}-\d{2}-\d{2}\b')
PHONE = re.compile(r'(?<![\w/])(?:\+[\d(). -]{8,24}|\(?\d[\d(). -]{8,20})(?![\w/])')
SECRET = re.compile(r'''(?ix)
    (?:gh[pousr]_[a-z\d]{25,}|github_pat_[a-z\d_]{25,}|xox[baprs]-[a-z\d-]{12,}|
    (?:sk|rk)_(?:live|test)_[a-z\d]{12,}|\bbearer\s+[a-z\d_.-]{20,}|
    (?:AKIA|ASIA)[A-Z\d]{16}|-----BEGIN\s+(?:[A-Z]+\s+)*PRIVATE\s+KEY-----|
    \b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password)\s*[:=]\s*["']?[a-z\d_/+=.-]{12,})
''')
LINK = re.compile(r'(?<!!)\[[^\]\n]+\]\((<[^>]+>|[^\s)]+)\)')
FENCE = re.compile(r'^\s{0,3}(`{3,}|~{3,})(.*)$')


def privacy(text):
    text = unquote(text)
    if any(term.casefold() in text.casefold() for term in BANNED) or BANNED_REGEX.search(text):
        yield 'historical brand or spelling'
    for label, pattern in (('email', EMAIL), ('credential pattern', SECRET), ('local path', LOCAL_PATH)):
        if pattern.search(text):
            yield label
    # Remove ISO dates; require 10+ unprefixed or 8+ international digits.
    for candidate in PHONE.findall(DATE.sub(' ', text)):
        if sum(c.isdigit() for c in candidate) >= (8 if candidate.startswith('+') else 10):
            yield 'phone number'
            break


def markdown(path, text, tracked):
    if not text.endswith('\n'):
        yield 'missing final newline'
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        marker = FENCE.match(line)
        if marker:
            run, tail = marker.groups()
            if fence is None:
                fence = run
            elif run[0] == fence[0] and len(run) >= len(fence) and not tail.strip():
                fence = None
            continue
        if fence:
            continue
        # Two trailing spaces are valid Markdown hard breaks.
        if line.endswith('\t') or len(line) - len(line.rstrip(' ')) not in (0, 2):
            yield f'line {number}: trailing whitespace'
        for target in LINK.findall(line):
            target = unquote(target.strip('<>').split('#', 1)[0])
            if not target or re.match(r'^[a-z][a-z0-9+.-]*:', target, re.IGNORECASE):
                continue
            dest = (path.parent / target).resolve()
            if not dest.is_relative_to(ROOT) or not (dest in tracked or
                    dest.is_dir() and any(f.is_relative_to(dest) for f in tracked)):
                yield f'line {number}: broken relative link'
    if fence:
        yield 'unclosed fenced block'


def main():
    names = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode('utf-8').split('\0')
    tracked = {ROOT / name for name in names if name}
    findings = []
    examples = []
    for path in sorted(tracked):
        label = path.relative_to(ROOT).as_posix()
        if (any(SENSITIVE_NAME.search(component) for component in path.relative_to(ROOT).parts)
                or list(privacy(label)) or path.is_symlink()):
            findings.append('tracked sensitive filename or symlink (name suppressed)')
            continue
        try:
            text = path.read_text(encoding='utf-8')
        except (UnicodeError, OSError):
            findings.append(f'{label}: unreadable or non-UTF-8 file')
            continue
        findings.extend(f'{label}: {finding}' for finding in privacy(text))
        if '\0' in text:
            findings.append(f'{label}: binary content')
        if path.suffix == '.md':
            findings.extend(f'{label}: {finding}' for finding in markdown(path, text, tracked))
        if path.is_relative_to(ROOT / 'examples') and path.suffix.lower() != '.md':
            examples.append(path)
            if path.suffix != '.json':
                findings.append(f'{label}: examples must be JSON packs')
                continue
            try:
                pack = load_pack(path)
                if any(not fictional_booking(v['booking_url']) for v in pack.venues.values()):
                    msg = f'{label}: example booking links must use the fictional .example/reserve convention'
                    findings.append(msg)
                for result in (pack.plan(), pack.quality()):
                    findings.extend(f'{label}: {issue["code"]}' for issue in result['findings'])
                if pack.metrics:
                    pack.review()
            except (ValueError, OSError, OverflowError):
                findings.append(f'{label}: invalid example pack')
    for label in REQUIRED:
        path = ROOT / label
        if path not in tracked or not path.is_file() or not path.stat().st_size:
            findings.append(f'{label}: required file missing or empty')
    for label in ('README.md', 'NOTICE'):
        path = ROOT / label
        if path.is_file() and not all(a in path.read_text(encoding='utf-8') for a in ATTRIBUTION):
            findings.append(f'{label}: missing prescribed attribution')
    if not examples:
        findings.append('no tracked example packs')
    if findings:
        print('\n'.join(findings), file=sys.stderr)
        return 1
    print(f'Repository checks passed: {len(tracked)} tracked files, {len(examples)} validated example pack(s)')
    return 0


def fictional_booking(url):
    parts = urlsplit(url)
    return (parts.scheme == 'https' and parts.hostname is not None
            and parts.hostname.endswith('.example') and parts.netloc == parts.hostname
            and parts.path == '/reserve' and not (parts.query or parts.fragment))


if __name__ == '__main__':
    raise SystemExit(main())
