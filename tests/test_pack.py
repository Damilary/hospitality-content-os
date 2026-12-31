import copy
import json
import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from hospitality_os.core import PackError, load_pack
from scripts.check_repository import BANNED, ROOT, fictional_booking, markdown, privacy

EXAMPLE = ROOT / 'examples' / 'two-market-launch.json'


class PackTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'pack.json'
        self.sample = json.loads(EXAMPLE.read_text(encoding='utf-8'))

    def load(self, sample=None):
        self.path.write_text(json.dumps(self.sample if sample is None else sample), encoding='utf-8')
        return load_pack(self.path)

    def test_two_market_plan(self):
        pack = self.load()
        plan = pack.plan()
        self.assertTrue(plan['ok'])
        self.assertEqual(len(plan['calendar']), 12)
        self.assertEqual([len(m['venues']) for m in plan['markets']], [2, 1])
        for market in plan['markets']:
            self.assertTrue(all(p['actual_pct'] == 25 for p in market['mix'].values()))
            self.assertTrue(all(v['events'][0]['posts'] == 2 for v in market['venues']))

    def test_exact_tolerance_boundary(self):
        market = self.sample['markets'][0]
        market['mix'].update(promo=20, community=30)
        market['mix_tolerance_pp'] = 5
        self.assertTrue(self.load().plan()['ok'])
        market['mix_tolerance_pp'] = 4
        plan = self.load().plan()
        self.assertEqual({(i['subject'], i['detail']) for i in plan['findings']},
                         {('amber-coast', 'promo: reduce share'), ('amber-coast', 'community: add share')})

    def test_calendar_wrap_boundaries_and_market_specific_dayparts(self):
        expected = {'05:59': 'evening', '06:00': 'morning', '12:00': 'afternoon', '17:00': 'evening'}
        for clock, daypart in expected.items():
            with self.subTest(clock=clock):
                self.sample['posts'][0]['time'] = clock
                row = next(r for r in self.load().calendar() if r['post'] == self.sample['posts'][0]['id'])
                self.assertEqual((row['daypart'], row['timezone']), (daypart, 'Africa/Lagos'))
        self.sample['posts'][0]['time'] = self.sample['posts'][8]['time'] = '17:00'
        rows = {r['post']: r for r in self.load().calendar()}
        self.assertEqual(rows[self.sample['posts'][8]['id']]['daypart'], 'afternoon')

    def test_malformed_market_policy(self):
        for field, value, message in [
            ('timezone', 'Not/AZone', 'IANA timezone'),
            ('mix', {'promo': 26, 'community': 25, 'atmosphere': 25, 'proof': 25}, 'total 100'),
            ('posts_per_venue', {'min': 8, 'max': 10, 'max_per_day': 1}, 'impossible'),
            ('dayparts', [{'id': 'early', 'start': '00:00', 'end': '12:00'}], 'cover all'),
            ('dayparts', [{'id': 'all', 'start': '00:00', 'end': '00:00'},
                          {'id': 'early', 'start': '00:00', 'end': '12:00'}], 'overlapping'),
        ]:
            with self.subTest(field=field, message=message):
                sample = copy.deepcopy(self.sample)
                sample['markets'][0][field] = value
                with self.assertRaisesRegex(PackError, message):
                    self.load(sample)

    def test_missing_required_fields(self):
        for group, field in [('venues', 'district'), ('events', 'guest_details'), ('posts', 'cta')]:
            with self.subTest(group=group, field=field):
                sample = copy.deepcopy(self.sample)
                del sample[group][0][field]
                with self.assertRaisesRegex(PackError, f'{group}/0: invalid required'):
                    self.load(sample)

    def test_invalid_dates_unknown_fields_and_types(self):
        for group, key, value in [('posts', 'date', '2026-02-30'), ('posts', 'time', '24:00'),
                                  ('posts', 'time', '13:00\n'), ('posts', 'id', 'line\n'),
                                  ('venues', 'unrecognized', 'value'),
                                  ('performance', 'bookings', True), ('performance', 'bookings', -1)]:
            with self.subTest(group=group, key=key, value=value):
                sample = copy.deepcopy(self.sample)
                sample[group][0][key] = value
                with self.assertRaises(PackError):
                    self.load(sample)

    def test_cross_reference_and_week_checks(self):
        changes = [('venues', 'market', 'elsewhere', 'known market'),
                   ('venues', 'booking_url', 'http://demo.example/reserve', 'HTTPS'),
                   ('posts', 'event', 'paper-moon-event', 'wrong venue'),
                   ('posts', 'venue', 'other', 'unknown venue'),
                   ('posts', 'date', '2026-07-13', 'outside the pack week'),
                   ('performance', 'post', 'other', 'unknown post')]
        for group, key, value, message in changes:
            with self.subTest(group=group, key=key):
                sample = copy.deepcopy(self.sample)
                sample[group][0][key] = value
                with self.assertRaisesRegex(PackError, message):
                    self.load(sample)
        self.sample['week_start'] = '2026-07-07'
        with self.assertRaisesRegex(PackError, 'Monday'):
            self.load()

    def test_duplicate_ids_rejected(self):
        for group in ('markets', 'venues', 'events', 'posts', 'performance'):
            sample = copy.deepcopy(self.sample)
            sample[group].append(sample[group][0])
            with self.subTest(group=group), self.assertRaisesRegex(PackError, 'Duplicate'):
                self.load(sample)

    def test_duplicate_properties_and_nonfinite_values(self):
        for raw in ('{"version":1,"version":1}', '{"version":NaN}', '{"version":1e999}'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                self.path.write_text(raw, encoding='utf-8')
                load_pack(self.path)

    def test_cadence_limits_collisions_and_event_cutoff(self):
        self.sample['posts'][0].update(date='2026-07-10', time='19:01')
        self.sample['posts'][1].update(date='2026-07-10', time='19:01')
        self.sample['markets'][0]['posts_per_venue'].update(min=5)
        plan = self.load().plan()
        self.assertEqual({x['code'] for x in plan['findings']},
                         {'weekly-cadence', 'daily-cadence', 'slot-collision', 'event-timing', 'event-cadence'})
        self.sample['posts'][0]['time'] = '19:00'
        self.assertNotIn('event-timing', {x['code'] for x in self.load().plan()['findings']})

    def test_empty_market_does_not_distort_other_market(self):
        self.sample['posts'] = self.sample['posts'][:8]
        self.sample.pop('performance')
        plan = self.load().plan()
        self.assertTrue(all(i['subject'] != 'amber-coast' for i in plan['findings']))
        self.assertIsNone(plan['markets'][1]['mix']['proof']['actual_pct'])
        self.assertIn('no-market-posts', {i['code'] for i in plan['findings']})

    def test_quality_daily_and_no_posts(self):
        pack = self.load()
        self.assertEqual(pack.quality(date(2026, 7, 7))['checked'], 3)
        self.assertEqual(pack.quality(date(2026, 7, 6))['checked'], 0)
        with self.assertRaisesRegex(PackError, 'within the pack week'):
            pack.quality(date(2026, 7, 13))

    def test_quality_flags_and_asset_policy_bounds(self):
        post = self.sample['posts'][0]
        post.update(caption='BeSt EvEr', cta='Reserve')
        del post['offer']
        post['asset'].update(width=1079, duration_seconds=1)
        del post['asset']['alt_text']
        self.sample['posts'][2]['asset']['duration_seconds'] = 45
        quality = self.load().quality()
        self.assertEqual({i['code'] for i in quality['findings']},
                         {'caption-length', 'brand-voice', 'cta', 'offer', 'asset-size', 'asset-image'})
        self.sample['posts'][2]['asset']['duration_seconds'] = 45.1
        self.assertIn('asset-duration', {i['code'] for i in self.load().quality()['findings']})

    def test_review_sums_weights_and_coverage(self):
        review = self.load().review()
        self.assertEqual((review['reported'], review['posts'], review['booking_clicks'], review['bookings']),
                         (11, 12, 130, 26))
        self.assertEqual(review['booking_conversion_pct'], 20)
        self.assertEqual(review['missing'], ['copper-spoon-proof'])
        self.sample['performance'][0].update(booking_clicks=30, bookings=20)
        changed = self.load().review()
        expected_rate = round(100 * changed['bookings'] / changed['booking_clicks'], 2)
        self.assertEqual(changed['booking_conversion_pct'], expected_rate)

    def test_review_zero_and_absent_metrics(self):
        row = dict.fromkeys(('impressions', 'engagements', 'booking_clicks', 'bookings'), 0)
        self.sample['performance'] = [dict(row, post=self.sample['posts'][0]['id'])]
        review = self.load().review()
        self.assertIsNone(review['booking_conversion_pct'])
        self.assertIn('instrumentation', ' '.join(review['actions']))
        del self.sample['performance']
        with self.assertRaisesRegex(PackError, 'at least one'):
            self.load().review()

    def cli(self, *args):
        return subprocess.run([sys.executable, '-m', 'hospitality_os', *map(str, args)], cwd=ROOT,
                              check=False, capture_output=True, text=True, encoding='utf-8')

    def test_cli_json_and_help_for_every_command(self):
        for command in ('validate', 'calendar', 'plan', 'quality', 'review'):
            with self.subTest(command=command):
                help_result = self.cli(command, '--help')
                self.assertEqual(help_result.returncode, 0, help_result.stderr)
                self.assertIn('--json', help_result.stdout)
                result = self.cli(command, EXAMPLE, '--json')
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIsInstance(json.loads(result.stdout), dict)

    def test_cli_review_markdown(self):
        result = self.cli('review', EXAMPLE)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('| Overall | 11/12 | 3250 | 312 | 130 | 26 | 20.00% |', result.stdout)

    def test_cli_failure_codes(self):
        self.sample['posts'][0]['cta'] = 'Maybe'
        self.load()
        result = self.cli('quality', self.path, '--json')
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)['findings'][0]['code'], 'cta')
        self.path.write_text('{}', encoding='utf-8')
        result = self.cli('validate', self.path, '--json')
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')
        self.assertIn('invalid required', result.stderr)


class RepositoryGateTests(unittest.TestCase):
    def test_privacy_detects_synthetic_patterns(self):
        for value, finding in [(BANNED[0].upper(), 'historical brand or spelling'),
                               (BANNED[1], 'historical brand or spelling'),
                               ('person' + chr(64) + 'venue.example', 'email'),
                               ('person' + '%40' + 'venue.example', 'email'),
                               ('+1 ' + '202 ' + '555 ' + '0100', 'phone number'),
                               ('gh' + 'p_' + 'z' * 36, 'credential pattern'),
                               ('C:' + '/Users/' + 'Fiction', 'local path')]:
            with self.subTest(finding=finding):
                self.assertIn(finding, list(privacy(value)))
        self.assertEqual(list(privacy('2026-07-06; https://fiction.example/reserve; @[HANDLE]')), [])

    def test_example_url_compares_hostname_not_suffix_of_url(self):
        self.assertTrue(fictional_booking('https://bench.example/reserve'))
        self.assertFalse(fictional_booking('https://not-fiction.invalid/bench.example/reserve'))
        self.assertFalse(fictional_booking('https://bench.example/reserve?tracking=yes'))

    def test_markdown_gate(self):
        source = ROOT / 'README.md'
        target = ROOT / 'NOTICE'
        self.assertFalse(list(markdown(source, '[notice](NOTICE)\n', {target})))
        issues = list(markdown(source, '[notice](missing.md) \n```sh\nunfinished\n', {target}))
        self.assertEqual(len(issues), 3)


if __name__ == '__main__':
    unittest.main()
