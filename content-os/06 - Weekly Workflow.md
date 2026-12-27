# Weekly Publishing Workflow

**System:** Hospitality Content OS  
**Version:** v1.0  
**Status:** Reusable Template  
**License:** Apache-2.0

---

## 1. The Weekly Lifecycle

Every week, the social media team executes a structured lifecycle to gather media, curate assets, write copy, and schedule posts.

```
Monday (Analytics) ➔ Tuesday (Curation) ➔ Wednesday (Copywriting) ➔ Thursday (Scheduling) ➔ Friday-Sunday (Live Coverage)
```

---

## 2. Step-by-Step Operations

### Step 1: Week Initialization
Every Monday morning, run the automated folder generator script to create the current week's content pack.
* **Script location:** `scripts/New-WeeklyContentPack.ps1`
* **Command:**
  ```powershell
  .\scripts\New-WeeklyContentPack.ps1
  ```
* This creates a folder under `Weeks/YYYY-MM-DD_to_YYYY-MM-DD_Content_Pack/` with the required directories.

### Step 2: Intake & Sorting
* Drop all raw media (images/videos) received from photographers/designers into `00_INBOX_From_Drive/`.
* Librarian Agent parses incoming context, adds notes to `10_Notes/context_intake.md` (via `your context intake log`).

### Step 3: Media Curation
* Review inbox media and move files to:
  * `01_Feed_Carousels/` for static slide posts.
  * `02_Reels_and_TikTok/` for video assets.
  * `03_Story_Uploads/` for immediate stories.
* Archive unselected assets in `09_Hold_For_Review/`.

### Step 4: Copywriting & Approval
* Draft all copy inside `06_Copy_Bank/captions.md`.
* Once approved by the team lead, mark status as `APPROVED`.

### Step 5: Scheduling & Receipts
* Schedule Approved posts on Publer (batches of up to 10) or stage them for mobile upload.
* Once posted, save the details in `08_Posted_Receipts/`.
