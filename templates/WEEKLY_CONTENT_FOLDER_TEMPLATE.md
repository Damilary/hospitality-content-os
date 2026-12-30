# Weekly Content Folder Template

Purpose: Repeatable local folder structure for each week's [Brand Name] content.

## Folder Name

```text
YYYY-MM-DD_to_YYYY-MM-DD_Content_Pack
```

Example:

```text
2026-07-06_to_2026-07-12_Content_Pack
```

## Folder Structure

```text
00_INBOX_From_Drive/
01_Feed_Carousels/
  Celebrity_Moments/
  Ladies_Moments/
  Crowd_Energy/
  VIP_Birthday/
  DJ_Host_Performance/
  Recap/
02_Reels/
  Raw/
  Selected/
  Posted/
03_Stories/
  Raw/
  Selected/
  Posted/
04_TikTok/
  Raw/
  Selected/
  Posted/
05_Snapchat/
  Raw/
  Selected/
  Posted/
06_Copy_Bank/
07_Selected_For_Posting/
08_Posted_Receipts/
09_Hold_For_Review_Do_Not_Delete/
10_Notes/
```

## Required Files

```text
README.md
10_Notes/context_intake.md
06_Copy_Bank/captions.md
08_Posted_Receipts/posting_tracker.csv
```

## Posting Tracker Columns

```csv
date,platform,event,asset_name,post_type,caption_file,status,url_or_receipt,notes
```

## Naming Rules

Use clear filenames:

```text
YYYYMMDD_event_platform_intent_###.ext
```

Examples:

```text
20260712_signature_sunday_ig_carousel_cover_001.jpg
20260712_signature_sunday_story_crowd_003.mp4
20260711_signature_friday_tiktok_dj_drop_002.mp4
```

## Intent Rules

| Intent | Use |
| --- | --- |
| Celebrity_Moments | Recognizable public figures, artists, actors, creators, high-value guests. |
| Ladies_Moments | Elegant guest photos, beauty, fashion, lifestyle carousel content. |
| Crowd_Energy | Dance floor, groups, cheering, peak room energy. |
| VIP_Birthday | Birthday tables, sparklers, bottle service, reserved table celebrations. |
| DJ_Host_Performance | DJ booth, hype moments, mic moments, artist performance. |
| Recap | Mixed best-of moments from the week/event. |

## Do Not Delete Rule

Rejected or unused assets should move to `09_Hold_For_Review_Do_Not_Delete`, not be deleted or treated as dead archive. This protects source material and lets later agents re-check options.
