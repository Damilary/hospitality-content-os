# Hospitality Content OS

Plan a publishing week, check pre-publish quality, and review booking results across hotels, lounges, restaurants, and event venues. The local CLI never posts, schedules, connects to a platform, or opens booking links.

Created by **Abdulrahman Damilare Jimoh** and **[Veloce Creative](https://github.com/veloce-creative)**.

## Why I built this

When I ran weekly content operations across multiple event nights, the bottleneck was rarely writing a single caption. It was keeping briefs, dayparts, event promos, post-event recaps, approvals, and booking links aligned across venues when everything moved through chat threads on tight deadlines. I generalized that operating workflow into this local schema-validated CLI and guide library so hospitality teams can plan a week, catch publishing errors early, and review aggregate booking signals without handing live posting access to any script.

## Quickstart

Use Python 3.11 or later. Create a virtual environment with `python -m venv .venv` and activate it (`source .venv/bin/activate` on Unix; `.venv\Scripts\Activate.ps1` in PowerShell). From the repository root:

```sh
python -m pip install -r requirements.txt
python -m hospitality_os --help
python -m hospitality_os validate examples/two-market-launch.json --json
python -m hospitality_os calendar examples/two-market-launch.json
python -m hospitality_os plan examples/two-market-launch.json --json
python -m hospitality_os quality examples/two-market-launch.json --date 2026-07-07
python -m hospitality_os review examples/two-market-launch.json
python -m hospitality_os review examples/two-market-launch.json --json
```

To install the packaged command, run `python -m pip install .` in the virtual environment. Then `hospitality-os --help` works from any directory; pass an absolute pack path if outside the checkout.

See the [fictional worked example](examples/README.md) for expected results. Every command supports `--help` and `--json`. Exit `0` means successful evaluation, `1` means a plan or quality gate found violations on stdout, and `2` means invalid input or invocation (diagnostics on stderr). `validate` checks the input contract, not readiness to publish.

## Architecture and workflow

```mermaid
flowchart LR
    Brand[Brand Bible and voice guide] --> Pack[Weekly JSON pack]
    Pack --> Schema[JSON Schema and cross-reference checks]
    Schema --> Calendar[Market calendar and cadence plan]
    Schema --> Quality[Daily pre-publish checklist]
    Schema --> Review[Weekly Markdown and JSON review]
    Calendar --> Approval[Human approval]
    Quality --> Approval
    Review --> Next[Next weekly pack]
```

| Path | Purpose |
| --- | --- |
| [schemas](schemas/) | Draft 2020-12 contract covering markets, venues, events, posts, and performance. |
| [content-os](content-os/) | Brand, voice, publishing, community, events, analytics, and AI onboarding guides. |
| [playbooks](playbooks/) and [workflows](workflows/) | Platform strategy and repeatable content operations. |
| [templates](templates/) | Guest survey and weekly folder templates. |
| [PowerShell folder generator](scripts/New-WeeklyContentPack.ps1) | Optional working folders, copy banks, and posting tracker. |

## Configure a real pack privately

- Copy the example outside public Git or into ignored `content-packs/`. Set a Monday `week_start` and an IANA timezone per market. Dates and times are local wall times, not synchronized timestamps. Check DST transitions in your scheduler.
- Configure dayparts with inclusive start and exclusive end. Windows may wrap midnight; one equal start/end window covers 24 hours. All minutes must be covered without overlaps.
- Set the four pillar targets to total 100. Percentage-point tolerance is inclusive. Mix is checked per market; small packs may need more tolerance. The planner shows where to add or reduce share without modifying input.
- Set venue weekly and daily cadences and the minimum linked posts per event. Promo cannot follow an event; proof cannot precede it. Slot collisions are checked per venue.
- Run `quality` before human approval. It checks caption rules, an action verb plus objective in the CTA, offer presence, and declared asset metadata. The schema requires venue and event details. A reviewer must verify accuracy, offer terms, CTA clarity, brand fit, and the actual assets. A date with `checked: 0` is not an approval.
- The schema uses JSON Schema Draft 2020-12. Store packs as UTF-8 JSON; YAML is not accepted by the CLI. Start a new week by copying a fictional pack into private storage and replacing the week and records together.
- Add aggregate performance counters per post. Rates use summed counters. Booking conversion is bookings divided by booking clicks; zero denominators yield `null`. Reviews require at least one reporting row and flag missing coverage before comparison.

Never commit live venue details, private client names or assets, guest data, contact information, credentials, or posting receipts. The public checks catch known strings and common patterns, not every private detail. Use human review for public contributions as well.

## Contributing and license

See [CONTRIBUTING](CONTRIBUTING.md) for checks and [SECURITY](SECURITY.md) for private reporting. Distributed under [Apache License 2.0](LICENSE); retain [NOTICE](NOTICE) when redistributing.
