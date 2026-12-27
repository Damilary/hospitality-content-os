---
name: hospitality-content-ops
description: Onboard a hospitality venue into Hospitality Content OS, generate weekly content packs, apply the 5-step Decision Framework, write platform captions, and keep client media and PII out of Git.
---

# Hospitality Content Ops

Use this skill when adapting or operating Hospitality Content OS for a restaurant, lounge, rooftop bar, hotel, or event venue.

## 1. Onboard a new venue

1. Clone this template into a private brand repository before adding real client details.
2. Search and replace the template placeholders across `content-os/`, `playbooks/`, `templates/`, `workflows/`, and `scripts/`:
   - `[Brand Name]`
   - `@[BRAND_HANDLE]`
   - `#[BrandTag]`
   - `[CLIENT_WHATSAPP_NUMBER]`
   - `[CLIENT_WHATSAPP_DIGITS]`
   - `[VENUE_ADDRESS]`
   - `[VENUE_DISTRICT], [CITY]`
3. Fill out `content-os/00 - Brand Bible.md` first (positioning, weekly event identities, guest segments, dress code, hours, and booking policy).
4. Fill out `content-os/00A - Brand Voice Guide.md` second (tone rules, forbidden phrases, local phrasing, and caption rhythm).
5. Confirm `content-os/23 - AI Onboarding Pack.md` reflects the finalized brand identity before sharing the repo with writers, editors, or AI assistants.

## 2. Generate a weekly content pack

Run the PowerShell generator from the repository root (pass any date in the target week; it normalizes to Monday):

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\New-WeeklyContentPack.ps1 -WeekStart "2026-07-06"
```

This creates a dated folder under `content-packs/Weeks/YYYY-MM-DD_to_YYYY-MM-DD_Content_Pack/` containing:
- `00_INBOX_From_Drive` through `10_Notes`
- `06_Copy_Bank/captions.md`
- `08_Posted_Receipts/posting_tracker.csv`
- `10_Notes/context_intake.md`

Use `-Force` only when you want to recreate missing subfolders in an existing pack. Never delete source media; move unused clips or photos into `09_Hold_For_Review_Do_Not_Delete`.

## 3. Apply the 5-step Decision Framework

For every candidate asset (`content-os/05 - Decision Framework.md`):

1. **Core Venue Rule:** Verify the asset strengthens "Why should someone choose [Brand Name]?"
2. **Objective:** Pick one primary objective (Reach, Engagement, Reservations, Followers, or Brand Awareness).
3. **Platform:** Route to the strongest surface (Instagram Feed, Instagram Stories, TikTok, or Snapchat) rather than cross-posting blindly.
4. **Format:** Match Reel to Reach/Followers, Carousel to Engagement/Social Proof, Flyer/Lineup to Reservations/Info, and Story to urgency/conversion.
5. **CTA & Checklist:** Pair a single matching CTA, check media sharpness (`content-os/15 - Media Rating Guide.md`), limit hashtags to 5, and include the location tag `[VENUE_DISTRICT], [CITY]`.

## 4. Write platform captions

Follow the venue's voice guide and `playbooks/PLATFORM_CONTENT_STRATEGY.md`:
- Lead with a short, specific hook grounded in the event or guest moment.
- Add brief body context (night, vibe, lineup, or reservation cue).
- End with one clear CTA tied to the objective.
- Include up to 5 relevant hashtags only when requested.
- Avoid generic nightlife clichés, fake scarcity, or exaggerated dominance claims.
- Keep DM/comment replies short, warm, and human (`content-os/07 - Community SOP.md` and `content-os/14 - Comment Hijack Playbook.md`).

## 5. Keep client media and PII out of Git

Before committing any changes:
- Confirm `content-packs/`, `Weeks/`, `DROPS/`, images, videos, and receipt screenshots remain untracked and gitignored.
- Scan staged files to verify zero real phone numbers, private guest handles, street addresses, logins, API keys, or local filesystem paths slipped into templates or docs.
- Never publish public templates with real client data.
