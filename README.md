<p align="center">
  <a href="https://adaptappsai.com/ocarina-tracker/ocarina-of-time-100-percent-checklist/"><img src="https://adaptappsai.com/ocarina-tracker/ocarina-of-time-100-percent-checklist/assets/icon.png" width="120" alt="Ocarina Tracker icon"></a>
</p>

# Ocarina Tracker: 100% Guide

**An unofficial fan-made 100% checklist for the Ocarina of Time remake on Nintendo Switch 2.** Track every Gold Skulltula, Heart Piece, bottle, mask and more, sorted by list and by area, so you always know what's left and where to go next.

<p>
  <a href="https://apps.apple.com/us/app/ocarina-tracker-100-guide/id6843240197"><img src="https://tools.applemediaservices.com/api/badges/download-on-the-app-store/black/en-us" height="60" alt="Download on the App Store"></a>
  <a href="https://play.google.com/store/apps/details?id=com.ocarina.tracker"><img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" height="60" alt="Get it on Google Play"></a>
</p>

**Website and guide:** [Ocarina of Time 100% checklist: every Gold Skulltula and Heart Piece](https://adaptappsai.com/ocarina-tracker/ocarina-of-time-100-percent-checklist/) · [All Adaptation Apps](https://adaptappsai.com/)

<p>
  <img src="https://adaptappsai.com/ocarina-tracker/ocarina-of-time-100-percent-checklist/assets/shot-1.jpg" width="220" alt="Ocarina Tracker screenshot">
  <img src="https://adaptappsai.com/ocarina-tracker/ocarina-of-time-100-percent-checklist/assets/shot-2.jpg" width="220" alt="Ocarina Tracker screenshot">
  <img src="https://adaptappsai.com/ocarina-tracker/ocarina-of-time-100-percent-checklist/assets/shot-3.jpg" width="220" alt="Ocarina Tracker screenshot">
</p>

- Gold Skulltulas, each with a hint and what you need to reach it
- Heart Pieces, Bottles, Masks, the Trading Quest, Fairy Thoughts, Great Fairy Fountains and Side Quests
- An Areas tab that shows everything left in each place, and Young/Adult switching to see what you can grab right now
- Search across every list, and checklists that update on their own when the remake is patched
- No account or sign-in; your progress stays on your device and works offline

Ocarina Tracker is not affiliated with or endorsed by Nintendo. Every checklist is fan-written in our own words, with original art.

---

## About this repository: Ocarina Tracker checklist content

Public checklist content for **Ocarina Tracker**, the unofficial fan checklist
app for the Ocarina of Time remake (Switch 2). The app downloads these files
from this repo (served by GitHub Pages) every time it launches, so **editing
a file here updates the checklist inside the app — no app-store update
needed.**

- Live content: https://teemopower.github.io/ocarina-tracker-content/content/manifest.json
- App repo: https://github.com/teemopower/ocarina-tracker (private)

## How it works

1. On launch the app fetches `content/manifest.json`.
2. If the manifest `version` is newer than the one on the phone, the app
   downloads every list file, checks them, and switches to the new content.
3. If the phone is offline, the download fails, or a file looks wrong, the
   app keeps using the checklist it already has (the one built into the app
   as a fallback). The checklist is never empty or broken because of a bad
   update.

## Files

```
content/
  manifest.json            — version number, update date, list of files + counts
  skulltulas.json          — Gold Skulltulas (100)
  heart-pieces.json        — Heart Pieces (36)
  bottles.json             — Bottles (5)
  masks.json               — Masks (8)
  trading-quest.json       — Trading Quest (11)
  fairy-thoughts.json      — Fairy Thoughts (24)
  fountains.json           — Great Fairy Fountains (6)
  side-quests.json         — Side Quests from the Threads of Time log (7)
  hall-of-fallen-foes.json — Hall of Fallen Foes (10 bosses, 75 enemies, 3 trials)
  watchouts.json           — notes on the Watch-outs screen (app 1.2+)
```

## The data format

### A list file (e.g. `fairy-thoughts.json`)

```json
{
  "id": "fairy",
  "title": "Fairy Thoughts",
  "subtitle": "23 thoughts · new in the remake",
  "icon": "sparkles",
  "items": [ ... ]
}
```

- `id` — short stable id for the list. Never change it once published.
- `title` — the name shown in the app.
- `subtitle` — one line under the title, e.g. `23 thoughts · new in the remake`.
- `icon` — one of: `skull`, `heart`, `flask`, `smile`, `route`, `sparkles`,
  `swords`, `flame`, and (from app 1.2) `star`, `map`, `key`, `gem`, `fish`,
  `music`, `eye`, `shield`. Any other value is drawn as `sparkles` in 1.2+
  (app 1.1 and older reject it, which keeps those phones on the old content).
- `items` — the checklist entries, in the order they appear in the app.

### One checklist item

```json
{
  "id": "fairy-01",
  "title": "Rock west of the Castle Town entrance",
  "region": "Hyrule Field",
  "hint": "Just outside the Castle Town gate, a glowing mark sits on a rock to the west. ...",
  "era": "child",
  "needs": "Hookshot",
  "nightOnly": true,
  "remakeNote": "Brand-new in the Switch 2 remake."
}
```

- `id` (required) — unique across **all** lists, e.g. `skulltula-42`,
  `heart-17`, `fairy-09`. **Never reuse an id, and never rename one that
  is already published** — players' checkmarks are saved by id, so renaming
  one would un-check it for everyone.
- `title` (required) — short spot name.
- `region` (required) — in-game map area, e.g. `Kokiri Forest`.
- `hint` (required) — how to reach/collect it, in your own words.
- `era` (required) — `child`, `adult`, or `both` (either age can collect it).
- `needs` (optional) — item, song, or gear needed, e.g. `Hookshot`.
- `nightOnly` (optional) — `true` when it only appears at night.
- `remakeNote` (optional) — what changed vs the 1998 original, if anything.

### The Hall file (`hall-of-fallen-foes.json`)

```json
{
  "id": "hall",
  "title": "Hall of Fallen Foes",
  "subtitle": "Boss rematches, enemy statues & trials",
  "bosses": [ { "id": "boss-gohma", "name": "Gohma", "location": "Great Deku Tree", "hint": "...", "era": "child" } ],
  "enemies": [ { checklist item }, ... ],
  "trials": [ { checklist item }, ... ]
}
```

Bosses use `name` + `location` instead of `title` + `region`. Enemies and
trials are normal checklist items.

### The manifest (`content/manifest.json`)

```json
{
  "version": 1,
  "updatedAt": "2026-11-19",
  "totalItems": 242,
  "lists": [
    { "id": "skulltulas", "title": "Gold Skulltulas", "file": "content/skulltulas.json", "count": 100 }
  ],
  "hall": { "id": "hall", "title": "Hall of Fallen Foes", "file": "content/hall-of-fallen-foes.json", "bosses": 9, "enemies": 41, "trials": 3, "count": 53 }
}
```

- `version` — bump by **1** on every content change. The app only picks up
  a change when this number goes up.
- `updatedAt` — the date of the change, `YYYY-MM-DD`.
- `count` — the number of items in that file. It must match the file, or
  the app rejects the update.

## How to change the content

### Fix a typo or reword a hint

1. Open the list file (e.g. `content/fairy-thoughts.json`) and edit the text.
2. In `content/manifest.json`, bump `version` by 1 and set `updatedAt` to
   today's date. Do **not** change any `count`.
3. Commit and push. GitHub Pages publishes the change in about a minute.
4. The app picks it up on its next launch (or from About → Check for
   content updates).

### Add a new item

1. Add the item to the right list file, with a **new unique id** (next free
   number for that list, e.g. `fairy-24`).
2. In `content/manifest.json`, bump `version` by 1, set `updatedAt` to
   today, and update that list's `count` **and** `totalItems`.
3. Also update the list's `subtitle` if it states a number
   (e.g. `23 thoughts` → `24 thoughts`).
4. Commit and push.

### Add a whole new list

1. Create a new file, e.g. `content/new-list.json`, in the list-file format
   above, with a new unique `id`.
2. In `content/manifest.json`, add it to `lists`, bump `version` by 1, set
   `updatedAt` to today, and update `totalItems`.
3. Commit and push. (The list appears in the app automatically.)

### Remove an item

Prefer to keep it: deleting an entry also deletes that checkmark for
everyone who had it checked. If it really must go, delete it from its file,
then bump `version`, set `updatedAt`, and fix the `count` and `totalItems`
in the manifest.

## Before you push — check the JSON is valid

A single missing comma breaks the whole update (the app will keep the old
content, but nobody gets the fix). Check each file you edited:

```bash
python3 -m json.tool content/fairy-thoughts.json > /dev/null && echo OK
python3 -m json.tool content/manifest.json > /dev/null && echo OK
```

Or paste the file into any online JSON validator.

## Rules for the content

- **Your own words only.** Every hint is written from scratch. Never copy
  text from a guide, wiki, or walkthrough.
- **No Nintendo trademarks, art, screenshots, or music.** Place and item
  names are used only as factual identifiers so players can find them.
- **No spoilers beyond the checklist.** Hints say where something is and
  how to get it — nothing more.
- **Ids are forever.** Never reuse or rename a published id.
- **Counts must match.** If a file has 24 items, its manifest `count` must
  say 24 and `totalItems` must include them.


## Adding things as the remake gets mapped (no app update needed)

- **New spot in an existing list:** add the item to the list file, bump that
  list's `count` and `totalItems` in `manifest.json`, then bump `version`.
- **A whole new list** (e.g. a newly found collectible type): add a new list
  file, add it to `lists` in `manifest.json` with its `count`, add its count to
  `totalItems`, bump `version`. The app shows it as a new collection, in
  search, and in every area automatically.
- **New area:** just use the new place name in an item's `region`; the Areas
  tab picks it up.
- **Fix a hint or name:** edit it and bump `version`. Checkmarks are kept
  because they are saved by `id`.
- **Watch-outs notes** (`watchouts.json`, listed in the manifest as
  `"watchOuts": {"file": "content/watchouts.json"}`):
  `{"notes": [{"id", "title", "body", "tone": "warn"|"calm", "icon": "alert"|"save"|"people"|"repeat"|"clock"|"info"}]}`.
  Bump `version` after editing. A bad notes file never blocks a checklist update.

Always bump `version` — phones only download when it goes up.

---

Made by **Adaptation Apps**.
