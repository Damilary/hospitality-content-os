# Hospitality Content Workflows

Purpose: Repeatable workflows for turning raw chats, Drive media, and social context into organized content output.

## Workflow 1: Pasted Context Intake

**Use when:** User sends ChatGPT output, WhatsApp/Snapchat/Instagram snippets, captions, names, links, or scattered notes.

**Steps:**
1. Save the raw context or summary into `10_Notes/context_intake.md` inside the active weekly pack.
2. Extract facts: venue details, contacts, dates, handles, event names.
3. Extract copy: captions, hooks, story text, comments, DM replies.
4. Extract action items and add them to your team task board.
5. Mark verification status.
6. Note open questions and verification gaps before drafting copy.

**Output:**
- `Hospitality Content OS/10_Notes/context_intake.md`
- Your team task board

**Acceptance Check:**
- No secret values copied.
- Each handle/person claim has status.
- There is a clear next action or gap.

## Workflow 2: Weekly Content Pack Creation

**Use when:** Starting a new week or event batch.

**Command:**
```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\New-WeeklyContentPack.ps1 -WeekStart "2026-07-06"
```

**Steps:**
1. Create the weekly folder pack.
2. Put Drive downloads into `00_INBOX_From_Drive`.
3. Put raw user notes into `10_Notes/context_intake.md`.
4. Use `01_Feed_Carousels` intent folders to sort selected images.
5. Put captions and story lines into `06_Copy_Bank`.
6. Move screenshots/URLs of final posts into `08_Posted_Receipts`.

**Acceptance Check:**
- Every postable asset has a destination platform.
- Every posted asset has a receipt.
- Rejected assets stay in archive or inbox, not deleted.

## Workflow 3: Drive Media Curation

**Use when:** User shares or downloads a Drive folder.

**Steps:**
1. Confirm local folder path or Drive link.
2. If local media is available, inspect filenames and thumbnails/contact sheet.
3. Keep images and videos together by default; split only when there is a clear posting reason.
4. Group assets:
   - Celebrity moments
   - Ladies moments
   - Crowd energy
   - VIP/birthday
   - DJ/host
   - Bottle service
   - Recap
   - Flyers/promos
5. Select best carousel cover.
6. Create ordered slide list.
7. Generate caption and CTA.
8. Create story/reel/TikTok recommendations.

**Acceptance Check:**
- Cover image is strong enough for first slide.
- No unverified person is named publicly.
- Caption includes clear intent: FOMO, premium lifestyle, reservation, or recap.

## Workflow 9: Publer Batch Queue And Platform Split

**Use when:** User is preparing assets for Publer or platform-specific publishing batches.

**Inputs:**
- Curated posting assets
- Target platform(s)
- Maximum batch size

**Rules:**
1. Let the user visually choose the candidate images or clips first when possible.
2. Only after selection, order the chosen files with a publish tally before moving them.
3. Publer batches max out at 10 images per queue.
4. Name Publer folders by range, for example:
   - `Publer Feed Posts 1 - 10`
   - `Publer Feed Posts 11 - 20`
   - `Publer Feed Posts 21 - 30`
5. Rename the chosen files with a publish order prefix, for example:
   - `POST 01 - 2026-07-08 - file.png`
   - `POST 02 - 2026-07-08 - file.png`
6. When the user wants larger non-Publer bundles, continue numbering from the last batch and label the platform intent clearly:
   - `IG & TikTok Posts 1 - 15`
   - `IG & TikTok Posts 16 - 30`
7. If a batch includes both image and video, keep the master selection together unless the user asks for a platform split.
8. If the user is away from the laptop, prepare the Drive handoff link and any posting notes so the next device can continue without re-sorting.

**Steps:**
1. Receive the user's visually chosen set from the posting lane.
2. Sort the selected files into publish order.
3. Rename the selected files with `POST NN - date - original name`.
4. Move only the selected set into the Publer batch folder.
5. Leave the remainder in the posting lane or not-posting lane.
6. Track the published link, timestamp, and platform in the posted receipts folder.

**Acceptance Check:**
- Publer folders never exceed 10 images.
- Folder names and file names reflect the publish order.
- Multi-platform sets remain usable without extra manual sorting.
- Posted receipts are captured after publish.

## Workflow 10: Drop Folder Intake And Sorting

**Use when:** User has downloaded a Drive folder or pasted a Drive link and wants fast sorting.

**Inputs:**
- A downloaded Drive folder or link
- Optional pasted notes from the user
- A destination week/content pack

**Steps:**
1. Drop the material into the local intake bucket first.
2. Leave images and videos together unless there is a reason to split.
3. Keep individual file renaming optional.
4. Sort into the weekly pack only after you know the intended output.
5. Send graphics to feed or stories based on fit.
6. Keep one receipt note for what moved where.

**Acceptance Check:**
- Intake bucket is the first landing zone.
- No unnecessary splitting or renaming.
- The next agent can sort quickly without hunting for files.

## Workflow 11: Raw Intake Mirror

**Use when:** A downloaded Drive bundle lands in the Hospitality Content OS drop intake bucket and needs to be reflected into the active weekly pack.

**Steps:**
1. Leave the source download in the intake bucket.
2. Mirror the bundle into the active weekly pack under `00_INBOX_From_Drive`.
3. Keep the mirrored folder name aligned with the source bundle when practical.
4. Do not split images and videos unless a later curation pass asks for it.
5. Preserve the original bundle in the intake bucket as the source copy.

**Acceptance Check:**
- The intake copy remains available.
- The weekly pack has a mirrored copy ready for sorting.
- Nothing is renamed or split without a reason.

## Workflow 4: Caption Production

**Use when:** User says "caption", "story caption", "FOMO caption", "comment", "repost thought", or sends content context.

**Steps:**
1. Identify platform and asset type.
2. Pick one angle:
   - FOMO
   - Celebrity/artist presence
   - Ladies moments
   - Crowd energy
   - Birthday/VIP
   - Signature Sunday
   - Signature Friday
   - Reservation push
   - Feedback/survey
3. Draft 3 options unless user asks for one.
4. Include WhatsApp CTA only when it helps conversion.
5. Keep hashtags consistent and not overloaded.

**Acceptance Check:**
- Caption is not generic.
- Caption does not overclaim attendance or identity.
- Caption is short enough for the platform.

## Workflow 5: Community Replies And Reservations

**Use when:** User needs a DM/comment reply.

**Steps:**
1. Classify message:
   - Reservation lead
   - Compliment / tag
   - Influencer / collab
   - Complaint
   - Internal operations
2. Draft short response.
3. For reservations, include WhatsApp line and a paste-ready message.
4. For complaints, acknowledge and escalate.
5. For influencer/collab, keep warm and specific.

**Acceptance Check:**
- Does not invent prices, deposits, guestlist rules, or menu items.
- Uses public reservation number only.
- Does not sound desperate or overpromotional.

## Workflow 6: "How To Locate [Brand Name]" Content Series

**Use when:** Creating direction content for guests.

**Post Set:**
1. After you book your reservation.
2. Coming from [Neighboring District A].
3. Coming from [Neighboring District B].
4. Flying into [City] / visiting [Country].
5. Need help finding us tonight.

**Core Copy Template:**
```text
Booked your table at [Brand Name]?

We're at [VENUE_ADDRESS].

Need help with directions before you arrive? Message our reservation team on WhatsApp: [CLIENT_WHATSAPP_NUMBER].
```

**Acceptance Check:**
- Includes address.
- Routes live help to WhatsApp.
- Avoids risky transport guarantees.

## Workflow 7: Weekly Reporting

**Use when:** End of week or after a major event.

**Track:**
- Posts published
- Stories posted
- Reels/TikToks posted
- Best-performing content
- Reservation DMs
- Common guest questions
- Complaints/improvement requests
- Celebrity/influencer reposts
- Missed opportunities

**Report Output:**
```text
Week:
Events:
Top content:
Reservation signals:
UGC/reposts:
What worked:
What to improve:
Next week priorities:
```

**Acceptance Check:**
- Includes actual receipts where available.
- Separates facts from guesses.
- Produces next-week tasks.

## Workflow 8: Customer Experience Survey Builder

**Use when:** User wants feedback questions, story polls, QR forms, or interview prompts.

**Inputs:**
- Survey objective
- Target format: IG story poll, QR form, in-person interview, recap story, or caption prompt
- Desired tone: premium, conversational, direct, or short

**Steps:**
1. Use the reusable survey template as the base.
2. Keep question wording exact unless the user asks for a rewrite.
3. For IG stories, compress each question to 2-4 response options where possible.
4. For interviews, keep the questions open and human.
5. Add one final open comment prompt at the end if the format allows it.
6. Save the finalized survey set in the weekly content pack copy bank.

**Acceptance Check:**
- Questions are clear and useful.
- Answer options are short enough for the target format.
- Questions can actually produce operational insights.
- Survey content is saved in a reusable template or weekly pack.
