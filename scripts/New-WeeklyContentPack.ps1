param(
    [datetime]$WeekStart = (Get-Date),
    [string]$Root = (Join-Path (Get-Location) "content-packs"),
    [switch]$Force
)

$ErrorActionPreference = "Stop"

function Get-WeekStartMonday {
    param([datetime]$Date)
    $day = [int]$Date.DayOfWeek
    if ($day -eq 0) { $day = 7 }
    return $Date.Date.AddDays(1 - $day)
}

$start = Get-WeekStartMonday -Date $WeekStart
$end = $start.AddDays(6)
$folderName = "{0}_to_{1}_Content_Pack" -f $start.ToString("yyyy-MM-dd"), $end.ToString("yyyy-MM-dd")
$weeksRoot = Join-Path $Root "Weeks"
$packRoot = Join-Path $weeksRoot $folderName

if ((Test-Path -LiteralPath $packRoot) -and -not $Force) {
    Write-Host "Weekly content pack already exists: $packRoot"
    Write-Host "Use -Force to ensure subfolders/files are present."
}

$folders = @(
    "00_INBOX_From_Drive",
    "01_Feed_Carousels\Celebrity_Moments",
    "01_Feed_Carousels\Ladies_Moments",
    "01_Feed_Carousels\Crowd_Energy",
    "01_Feed_Carousels\VIP_Birthday",
    "01_Feed_Carousels\DJ_Host_Performance",
    "01_Feed_Carousels\Recap",
    "02_Reels\Raw",
    "02_Reels\Selected",
    "02_Reels\Posted",
    "03_Stories\Raw",
    "03_Stories\Selected",
    "03_Stories\Posted",
    "04_TikTok\Raw",
    "04_TikTok\Selected",
    "04_TikTok\Posted",
    "05_Snapchat\Raw",
    "05_Snapchat\Selected",
    "05_Snapchat\Posted",
    "06_Copy_Bank",
    "07_Selected_For_Posting",
    "08_Posted_Receipts",
    "09_Hold_For_Review_Do_Not_Delete",
    "10_Notes"
)

New-Item -ItemType Directory -Force -Path $packRoot | Out-Null
foreach ($folder in $folders) {
    New-Item -ItemType Directory -Force -Path (Join-Path $packRoot $folder) | Out-Null
}

$readme = @"
# Weekly Hospitality Content Pack

Week: $($start.ToString("yyyy-MM-dd")) to $($end.ToString("yyyy-MM-dd"))
Created: $(Get-Date -Format "yyyy-MM-dd HH:mm:ss")

## Workflow

1. Put raw Drive downloads in 00_INBOX_From_Drive.
2. Sort media by intent under 01_Feed_Carousels, 02_Reels, 03_Stories, 04_TikTok, and 05_Snapchat.
3. Write captions in 06_Copy_Bank/captions.md.
4. Copy final selected assets into 07_Selected_For_Posting.
5. Store screenshots, URLs, and final proof in 08_Posted_Receipts.
6. Move unused assets to 09_Hold_For_Review_Do_Not_Delete; do not delete source media or treat held assets as trash.
7. Keep notes in 10_Notes/context_intake.md.

## Public CTA

Reservations: WhatsApp [CLIENT_WHATSAPP_NUMBER]
Address: [VENUE_ADDRESS]
"@

$captions = @"
# Captions

## Feed Carousel

## Reels

## Stories

## TikTok

## Snapchat

## Repost Thoughts

## Pin Comments
"@

$context = @"
# Context Intake

Paste raw notes, AI drafts, Drive links, event names, guest/celebrity handles, and posting instructions here.

## Raw Context

## Extracted Facts

## Captions Needed

## Gaps / Verification Needed
"@

$tracker = "date,platform,event,asset_name,post_type,caption_file,status,url_or_receipt,notes"

Set-Content -LiteralPath (Join-Path $packRoot "README.md") -Value $readme -Encoding UTF8
Set-Content -LiteralPath (Join-Path $packRoot "06_Copy_Bank\captions.md") -Value $captions -Encoding UTF8
Set-Content -LiteralPath (Join-Path $packRoot "10_Notes\context_intake.md") -Value $context -Encoding UTF8
Set-Content -LiteralPath (Join-Path $packRoot "08_Posted_Receipts\posting_tracker.csv") -Value $tracker -Encoding UTF8

Write-Host "Created/updated weekly hospitality content pack:"
Write-Host $packRoot
