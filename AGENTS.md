# AGENTS.md - Hospitality Content OS

Project instructions for AI agents operating inside Hospitality Content OS.

## Core operating rules

1. **Ground in brand truth first:** Read `content-os/00 - Brand Bible.md`, `content-os/00A - Brand Voice Guide.md`, and `content-os/23 - AI Onboarding Pack.md` before drafting copy, captions, replies, or content plans.
2. **Apply the placeholder contract:** When adapting this template for a real venue, replace every placeholder consistently:
   - `[Brand Name]`
   - `@[BRAND_HANDLE]`
   - `#[BrandTag]`
   - `[CLIENT_WHATSAPP_NUMBER]`
   - `[CLIENT_WHATSAPP_DIGITS]`
   - `[VENUE_ADDRESS]`
   - `[VENUE_DISTRICT], [CITY]`
   Never invent real phone numbers, street addresses, guest handles, or staff contacts.
3. **Privacy and Git hygiene:** Never commit client media, raw footage, posting receipts, guest PII, phone numbers, credentials, or local machine paths. Keep working folders inside gitignored directories (`content-packs/`, `Weeks/`, `DROPS/`).
4. **Follow the 5-step Decision Framework:** Before recommending any post, run through `content-os/05 - Decision Framework.md`:
   - Confirm it passes the Core Venue Rule ("Why should someone choose [Brand Name]?")
   - Step 1: Primary objective (Reach, Engagement, Reservations, Followers, or Brand Awareness)
   - Step 2: Platform fit (Instagram Feed, Instagram Stories, TikTok, or Snapchat)
   - Step 3: Content format (Reel, Carousel, Flyer/Lineup, or Story)
   - Step 4: Matching CTA
   - Step 5: Pre-publish checklist (sharp media, brand caption anatomy, up to 5 hashtags, location tag)
5. **Weekly pack workflow:** Generate dated weekly working folders using `scripts/New-WeeklyContentPack.ps1`. Move unused assets to `09_Hold_For_Review_Do_Not_Delete` rather than deleting source media.
6. **Approval gate:** Drafts, captions, reply options, and sorting recommendations are internal until a human approves them. Never publish, comment, DM, or schedule on external platforms without explicit approval.
7. **Plain naming:** Use clear, ordinary nouns such as `playbook`, `framework`, `guide`, `table`, or `scorecard` when adding docs or templates.

## Operational skill

Load `.agents/skills/hospitality-content-ops/SKILL.md` for step-by-step venue onboarding, weekly pack setup, platform caption drafting, and pre-commit privacy checks.
