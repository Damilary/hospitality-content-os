"""Validation and deterministic planning/reporting for one Monday-based week."""

import json
import re
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from jsonschema import Draft202012Validator, FormatChecker

_HERE = Path(__file__).resolve().parent
SCHEMA = _HERE / '_schemas' / 'pack.schema.json'
if not SCHEMA.is_file():
    SCHEMA = _HERE.parent / 'schemas' / 'pack.schema.json'
PILLARS = ('promo', 'community', 'atmosphere', 'proof')
METRICS = ('impressions', 'engagements', 'booking_clicks', 'bookings')


class PackError(ValueError):
    """Pack cannot be processed safely."""


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise PackError('Duplicate JSON property')
        result[key] = value
    return result


def _reject_constant(_):
    raise PackError('Non-finite JSON number')


def load_pack(path):
    data = json.loads(Path(path).read_text(encoding='utf-8'), object_pairs_hook=_unique_object,
                      parse_constant=_reject_constant)
    # Python also converts overflowing exponent literals to infinity.
    json.dumps(data, allow_nan=False)
    schema = json.loads(SCHEMA.read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(data), key=lambda e: (str(list(e.path)), e.validator))
    if errors:
        raise PackError('; '.join(f"{'/'.join(map(str, e.path)) or 'pack'}: invalid {e.validator}"
                                  for e in errors))
    return Pack(data)


def minute(clock):
    hour, mins = map(int, clock.split(':'))
    return hour * 60 + mins


def _index(rows, label, key='id'):
    result = {row[key]: row for row in rows}
    if len(result) != len(rows):
        raise PackError(f'Duplicate {label} identifier')
    return result


def _issue(code, subject, detail):
    return {'code': code, 'subject': subject, 'detail': detail}


class Pack:
    def __init__(self, data):
        self.data = data
        self.start = date.fromisoformat(data['week_start'])
        if self.start.weekday() != 0:
            raise PackError('week_start must be a Monday')
        self.end = self.start + timedelta(days=6)
        self.markets = _index(data['markets'], 'market')
        self.venues = _index(data['venues'], 'venue')
        self.events = _index(data['events'], 'event')
        self.posts = _index(data['posts'], 'post')
        self.metrics = _index(data.get('performance', []), 'performance post', 'post')
        self.clock = {}
        for mid, market in self.markets.items():
            try:
                ZoneInfo(market['timezone'])
            except (ZoneInfoNotFoundError, ValueError) as exc:
                raise PackError(f'{mid}: invalid IANA timezone') from exc
            if sum(market['mix'].values()) != 100:
                raise PackError(f'{mid}: mix targets must total 100')
            bounds = market['posts_per_venue']
            if bounds['min'] > min(bounds['max'], 7 * bounds['max_per_day']):
                raise PackError(f'{mid}: impossible minimum posting cadence')
            _index(market['dayparts'], 'daypart')
            clock = [None] * 1440
            for part in market['dayparts']:
                start, end = minute(part['start']), minute(part['end'])
                length = (end - start) % 1440 or 1440
                for offset in range(length):
                    point = (start + offset) % 1440
                    if clock[point] is not None:
                        raise PackError(f'{mid}: overlapping dayparts')
                    clock[point] = part['id']
            if None in clock:
                raise PackError(f'{mid}: dayparts must cover all 24 hours')
            self.clock[mid] = clock
        if set(self.markets) != {v['market'] for v in self.venues.values()}:
            raise PackError('Every market needs a venue and all venues need a known market')
        for vid, venue in self.venues.items():
            url = urlsplit(venue['booking_url'])
            if url.scheme != 'https' or not url.hostname or url.username or url.password:
                raise PackError(f'{vid}: booking_url must be HTTPS without user information')
        voice = data['brand_voice']
        if voice['min_caption_chars'] > voice['max_caption_chars']:
            raise PackError('Invalid caption length bounds')
        if any(not re.fullmatch(r'\w+', verb.strip()) for verb in voice['preferred_cta_verbs']):
            raise PackError('Preferred CTA verbs must be single words')
        for kind, rows in (('event', self.events), ('post', self.posts)):
            for key, row in rows.items():
                if row['venue'] not in self.venues:
                    raise PackError(f'{kind} {key}: unknown venue')
                if not self.start <= date.fromisoformat(row['date']) <= self.end:
                    raise PackError(f'{kind} {key}: date outside the pack week')
        for key, post in self.posts.items():
            if 'event' in post:
                event = self.events.get(post['event'])
                if event is None or event['venue'] != post['venue']:
                    raise PackError(f'post {key}: unknown event or wrong venue')
        if self.metrics.keys() - self.posts.keys():
            raise PackError('Performance references an unknown post')

    def calendar(self):
        rows = []
        for key, post in self.posts.items():
            venue = self.venues[post['venue']]
            market = self.markets[venue['market']]
            rows.append({
                'post': key,
                'date': post['date'],
                'time': post['time'],
                'market': market['id'],
                'timezone': market['timezone'],
                'venue': venue['id'],
                'pillar': post['pillar'],
                'event': post.get('event'),
                'daypart': self.clock[market['id']][minute(post['time'])],
            })
        return sorted(rows, key=lambda r: (r['date'], r['market'], r['time'], r['venue'], r['post']))

    def plan(self) -> dict[str, Any]:
        calendar = self.calendar()
        findings, markets = [], []
        for mid, market in sorted(self.markets.items()):
            market_rows = [r for r in calendar if r['market'] == mid]
            counts = Counter(r['pillar'] for r in market_rows)
            total = len(market_rows)
            mix = {}
            for pillar in PILLARS:
                count, target = counts[pillar], market['mix'][pillar]
                drift = count * 100 - target * total
                mix[pillar] = {
                    'count': count,
                    'target_pct': target,
                    'actual_pct': round(count * 100 / total, 2) if total else None,
                    'drift_pp': round(drift / total, 2) if total else None,
                    'direction': ('add' if drift < 0 else 'reduce')
                    if total and abs(drift) > market['mix_tolerance_pp'] * total else None,
                }
                if mix[pillar]['direction']:
                    findings.append(_issue('mix-drift', mid, f'{pillar}: {mix[pillar]["direction"]} share'))
            if not total and market['posts_per_venue']['min']:
                findings.append(_issue('no-market-posts', mid, 'No posts; mix cannot be evaluated'))
            venues = []
            for vid, venue in sorted(self.venues.items()):
                if venue['market'] != mid:
                    continue
                rows = [r for r in market_rows if r['venue'] == vid]
                bounds = market['posts_per_venue']
                if not bounds['min'] <= len(rows) <= bounds['max']:
                    detail = f'{len(rows)} posts; expected {bounds["min"]}–{bounds["max"]}'
                    findings.append(_issue('weekly-cadence', vid, detail))
                days = Counter(r['date'] for r in rows)
                slots = Counter((r['date'], r['time']) for r in rows)
                for day, count in sorted(days.items()):
                    if count > bounds['max_per_day']:
                        findings.append(_issue('daily-cadence', vid, f'{day}: {count} posts exceeds daily cap'))
                for (day, clock), count in sorted(slots.items()):
                    if count > 1:
                        findings.append(_issue('slot-collision', vid, f'{day} {clock}: {count} posts'))
                events = []
                for eid, event in sorted(self.events.items()):
                    if event['venue'] != vid:
                        continue
                    valid = 0
                    for row in rows:
                        if row['event'] != eid:
                            continue
                        slot = (row['date'], row['time'])
                        event_slot = (event['date'], event['time'])
                        if (row['pillar'] == 'proof' and slot < event_slot or
                                row['pillar'] == 'promo' and slot > event_slot):
                            detail = 'Promo cannot follow an event; proof cannot precede it'
                            findings.append(_issue('event-timing', row['post'], detail))
                        else:
                            valid += 1
                    minimum = market['min_posts_per_event']
                    if valid < minimum:
                        findings.append(_issue('event-cadence', eid, f'{valid} eligible posts; needs {minimum}'))
                    events.append({
                        'event': eid,
                        'date': event['date'],
                        'time': event['time'],
                        'posts': valid,
                        'minimum': minimum,
                    })
                dayparts = Counter(r['daypart'] for r in rows)
                venues.append({
                    'venue': vid,
                    'posts': len(rows),
                    'weekly_target': bounds,
                    'per_day': dict(sorted(days.items())),
                    'per_daypart': {p['id']: dayparts[p['id']] for p in market['dayparts']},
                    'events': events,
                })
            markets.append({'market': mid, 'timezone': market['timezone'], 'mix': mix, 'venues': venues})
        return {
            'ok': not findings,
            'week_start': self.start.isoformat(),
            'markets': markets,
            'calendar': calendar,
            'findings': findings,
        }

    def quality(self, day=None) -> dict[str, Any]:
        if day is not None and not self.start <= day <= self.end:
            raise PackError('Quality date must fall within the pack week')
        findings, checked = [], 0
        voice, policy = self.data['brand_voice'], self.data['asset_policy']
        for key, post in sorted(self.posts.items()):
            if day and post['date'] != day.isoformat():
                continue
            checked += 1
            text = post['caption'].strip()
            if not voice['min_caption_chars'] <= len(text) <= voice['max_caption_chars']:
                findings.append(_issue('caption-length', key, 'Caption is outside configured length'))
            if any(phrase.strip().casefold() in text.casefold() for phrase in voice['banned_phrases']):
                findings.append(_issue('brand-voice', key, 'Caption contains a banned phrase'))
            cta = post['cta'].strip().casefold()
            first = re.match(r'^(\w+)\s+(.+)$', cta)
            if (not first or first[1] not in {v.strip().casefold() for v in voice['preferred_cta_verbs']}
                    or not any(char.isalnum() for char in first[2])):
                findings.append(_issue('cta', key, 'Use a configured action verb followed by what to do'))
            if post['pillar'] == 'promo' and not post.get('offer'):
                findings.append(_issue('offer', key, 'Promotional posts require an explicit offer'))
            asset = post['asset']
            if asset['width'] < policy['min_width'] or asset['height'] < policy['min_height']:
                findings.append(_issue('asset-size', key, 'Asset dimensions are below the configured floor'))
            if asset['kind'] == 'video' and not 0 < asset.get('duration_seconds', 0) <= policy['max_video_seconds']:
                findings.append(_issue('asset-duration', key, 'Video duration missing or above configured maximum'))
            if asset['kind'] == 'image' and ('alt_text' not in asset or 'duration_seconds' in asset):
                findings.append(_issue('asset-image', key, 'Images need alt text and must not declare a duration'))
        return {
            'ok': not findings,
            'date': day.isoformat() if day else None,
            'checked': checked,
            'findings': findings,
        }

    def review(self) -> dict[str, Any]:
        def summarize(ids):
            observed = [self.metrics[key] for key in ids if key in self.metrics]
            totals = {metric: sum(row[metric] for row in observed) for metric in METRICS}

            def rate(a, b):
                return round(100 * totals[a] / totals[b], 2) if totals[b] else None

            return dict(posts=len(ids), reported=len(observed), missing=sorted(set(ids) - self.metrics.keys()),
                        **totals, engagement_pct=rate('engagements', 'impressions'),
                        booking_click_pct=rate('booking_clicks', 'impressions'),
                        booking_conversion_pct=rate('bookings', 'booking_clicks'))

        if not self.metrics:
            raise PackError('Review requires at least one reported performance row')
        by_market: dict[str, list[str]] = {key: [] for key in sorted(self.markets)}
        by_venue: dict[str, list[str]] = {key: [] for key in sorted(self.venues)}
        for key, post in self.posts.items():
            by_venue[post['venue']].append(key)
            by_market[self.venues[post['venue']]['market']].append(key)
        overall = summarize(list(self.posts))
        actions = []
        if overall['missing']:
            actions.append('Close reporting gaps before comparing venues or markets.')
        if overall['bookings'] > overall['booking_clicks']:
            actions.append('Reconcile booking attribution; reported bookings exceed tracked clicks.')
        if not overall['booking_clicks']:
            actions.append('Check booking-link instrumentation and CTA placement.')
        elif not overall['bookings']:
            actions.append('Review the booking journey and next-week offer clarity.')
        if not actions:
            actions.append('Compare conversion by venue and carry one measurable experiment into the next pack.')
        return dict(week_start=self.start.isoformat(), week_end=self.end.isoformat(), **overall,
                    markets={key: summarize(ids) for key, ids in by_market.items()},
                    venues={key: summarize(ids) for key, ids in by_venue.items()}, actions=actions)
