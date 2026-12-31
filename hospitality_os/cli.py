"""Command-line entry point; never publishes or calls external services."""

import argparse
import json
import sys
from datetime import date

from .core import load_pack

COMMANDS = {
    'validate': 'Validate pack schema and cross-references',
    'calendar': 'Render local-date publishing slots with market dayparts',
    'plan': 'Audit weekly mix, venue cadence and event coverage',
    'quality': 'Check voice, offer, CTA and asset metadata before approval',
    'review': 'Generate a weekly performance and booking review',
}


def review_markdown(result):
    rows = [('Overall', result), *result['markets'].items(), *result['venues'].items()]
    lines = [f'# Weekly review: {result["week_start"]} to {result["week_end"]}', '',
             '| Scope | Coverage | Impressions | Engagements | Booking clicks | Bookings | Conversion |',
             '| --- | --- | --- | --- | --- | --- | --- |']
    for label, row in rows:
        rate = row['booking_conversion_pct']
        conversion = 'n/a' if rate is None else f'{rate:.2f}%'
        lines.append(f'| {label} | {row["reported"]}/{row["posts"]} | {row["impressions"]} | '
                     f'{row["engagements"]} | {row["booking_clicks"]} | {row["bookings"]} | {conversion} |')
    if result['missing']:
        lines.extend(['', 'Missing reports: ' + ', '.join(result['missing'])])
    lines.extend(['', '## Next actions', '', *(f'- {action}' for action in result['actions'])])
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(prog='python -m hospitality_os', description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for name, help_text in COMMANDS.items():
        command = sub.add_parser(name, help=help_text, description=help_text)
        command.add_argument('pack', help='Path to a JSON pack')
        command.add_argument('--json', action='store_true', help='Emit machine-readable JSON to stdout')
        if name == 'quality':
            command.add_argument('--date', metavar='YYYY-MM-DD', help='Only check this market-local date')
    args = parser.parse_args(argv)
    try:
        pack = load_pack(args.pack)
        name = args.command
        if name == 'validate':
            result = {
                'ok': True,
                'week_start': pack.start.isoformat(),
                'markets': len(pack.markets),
                'venues': len(pack.venues),
                'posts': len(pack.posts),
            }
        elif name == 'calendar':
            result = {'ok': True, 'week_start': pack.start.isoformat(), 'calendar': pack.calendar()}
        elif name == 'quality':
            day = date.fromisoformat(args.date) if args.date else None
            if day and args.date != day.isoformat():
                raise ValueError('Date must use YYYY-MM-DD')
            result = pack.quality(day)
        else:
            result = getattr(pack, name)()
    except (OSError, ValueError, OverflowError) as error:
        print(f'error: {error}', file=sys.stderr)
        return 2
    if name == 'review' and not args.json:
        print(review_markdown(result))
    elif name == 'calendar' and not args.json:
        for row in result['calendar']:
            print('{date} {time} {timezone} | {market}/{venue} | {daypart} | {pillar} | {post}'.format(**row))
    elif name in ('plan', 'quality') and not args.json:
        print(f'{name}: {"PASS" if result["ok"] else "FAIL"}')
        if name == 'plan':
            for market in result['markets']:
                print(f'{market["market"]}: ' + ', '.join(f'{p}={m["count"]}' for p, m in market['mix'].items()))
        else:
            print(f'Posts checked: {result["checked"]}')
        for finding in result['findings']:
            print('{code}: {subject}: {detail}'.format(**finding))
    else:
        print(json.dumps(result, indent=2, allow_nan=False))
    return 0 if result.get('ok', True) else 1
