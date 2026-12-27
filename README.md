# Hospitality Content OS

Hospitality Content OS is a practical set of content templates, SOPs, caption guides, AI prompts, and weekly publishing workflows for hospitality, dining, and nightlife brands.

I originally tailored this as LoudOS for Loud Lagos, then generalized and sanitized it so restaurants, lounges, rooftop bars, hotels, and event venues can drop in their own brand details and run a steady weekly content operation.

## What is inside

| Path | Contents |
| --- | --- |
| `content-os/` | 25 core guides covering brand Bible, voice, captions, feed, stories, decision framework, weekly workflow, community SOP, analytics, AI adapters, media rating, onboarding, partnerships, campaigns, event coverage, and calendars. |
| `playbooks/PLATFORM_CONTENT_STRATEGY.md` | Platform-specific rules for Instagram, TikTok, and Snapchat, plus a live event capture checklist and batch queue naming rules. |
| `workflows/CONTENT_WORKFLOWS.md` | Step-by-step workflows for context intake, weekly pack setup, media curation, batching, caption writing, DM replies, directions posts, reporting, and surveys. |
| `templates/WEEKLY_CONTENT_FOLDER_TEMPLATE.md` | Folder layout and naming standard for sorting raw event media, selected posts, copy banks, receipts, and held assets. |
| `templates/CUSTOMER_EXPERIENCE_SURVEY_TEMPLATE.md` | Guest survey questions ready for Instagram Story polls, QR forms, or recap interviews. |
| `scripts/New-WeeklyContentPack.ps1` | PowerShell script that creates a dated weekly content folder pack with copy banks, context intake notes, and a CSV posting tracker. |

## Quick start

1. Clone this repository or copy it into your own private brand repo.
2. Search and replace these placeholders with your venue's details:
   - `[Brand Name]`
   - `@[BRAND_HANDLE]`
   - `#[BrandTag]`
   - `[CLIENT_WHATSAPP_NUMBER]`
   - `[CLIENT_WHATSAPP_DIGITS]`
   - `[VENUE_ADDRESS]`
   - `[VENUE_DISTRICT], [CITY]`
3. Fill in `content-os/00 - Brand Bible.md` and `content-os/00A - Brand Voice Guide.md` before sharing the repo with writers, editors, or AI assistants.
4. Generate your first weekly pack (PowerShell):

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\New-WeeklyContentPack.ps1 -WeekStart "2026-07-06"
```

Keep client media, raw folders, and posting receipts out of public Git. The `.gitignore` file already excludes `content-packs/`, `Weeks/`, `DROPS/`, and common image or video formats.

## Core operating docs

- `00 - Brand Bible.md`: Positioning, weekly event identities, and guest segments.
- `00A - Brand Voice Guide.md`: Tone rules, vocabulary bans, and caption rhythm.
- `05 - Decision Framework.md`: Five-step pre-publish check (objective, platform, format, CTA, quality gate).
- `06 - Weekly Workflow.md`: Monday-to-Sunday rhythm from analytics to live coverage.
- `07 - Community SOP.md` and `14 - Comment Hijack Playbook.md`: Replies for DMs, reservations, complaints, and organic comments.
- `15 - Media Rating Guide.md`: Scoring criteria so weak or repetitive clips stay out of the main feed.
- `23 - AI Onboarding Pack.md`: Short grounding prompt for ChatGPT, Gemini, or Claude sessions.

## Using with AI assistants

Start with `content-os/23 - AI Onboarding Pack.md`, then upload the core docs listed in `content-os/10 - Gemini Knowledge Base.md` or `content-os/11 - ChatGPT Knowledge Base.md` depending on your tool. Remind the assistant to pull live phone numbers, handles, and addresses from your edited `00 - Brand Bible.md` and to keep unpublished drafts internal until reviewed by a person.

## Origin and privacy note

This repository contains reusable templates only. All client phone numbers, street addresses, private staff contacts, guest handles, login references, raw media, and internal project logs were removed prior to publication.

## License

Licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE).
