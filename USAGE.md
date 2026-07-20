# 新幕ふるよにコモンズ (Shinmaku Furuyoni Commons) — NA Edition

**Target edition:** NA / 新幕 (New Act), S10-2 (final patch, January 2026)
**RE (Reprise / 再演) is deferred to future work.** RE assets and the RE download
script have been archived in `~/archive/`. This repo currently handles only NA.

## Source

**Official BakaFire resource pack** for 「桜降る代に決闘を」(Sakura Arms) — NA edition.

- **Page:** https://main-bakafire.ssl-lolipop.jp/furuyoni/na/rule.html
- **Full pack:** https://main-bakafire.ssl-lolipop.jp/furuyoni/na/dl/furuyoni_commons_na.zip
- **Petit (smaller subset):** https://main-bakafire.ssl-lolipop.jp/furuyoni/na/dl/furuyoni_commons_petit.zip

### RE (Reprise / 再演) — Deferred

The RE commons (`furuyoni_commons_re.zip`, ~1.5 GB) was downloaded and analyzed
during initial research (2026-07-20). It is the current edition but has a smaller
launch roster (13 goddesses vs NA's 26). RE source details are preserved in
`nym-hints.md` S3. When RE's roster grows, revisit. For now: **NA only.**

## Contents

- Card images (PNG)
- Board images
- Character standing art (立ち絵 / full-body portraits)
- Chibi character art
- Sakura crystals (桜花結晶 — game tokens)
- Area icons (領域アイコン)
- Package & title logos
- Poster-quality materials
- TRPG materials (Furuyoni RPG spinoff)

## Usage — Allowed ✅

- **Non-commercial** fan content: replays, strategy guides, review articles, videos, streams
- **Cropping, scaling, resizing** to fit layouts
- **Temporary effects** in videos (glow, bounce, color tint for atmosphere)
- **Format conversion** (PNG → WebP, JPG)
- **Simulator / network play tools** — with prior notification to BakaFire
- **Monetized videos/streams** — notify BakaFire if using commons images

## Usage — Prohibited ❌

- **Commercial use** without prior written approval (email support@sekiseiro.com)
- **Redistribution** of raw images — do not commit them to public repos
- **Modification** beyond cropping/scaling/effects — no altering colors or proportions in ways that misrepresent the original art
- **Use in unrelated works** — commons assets must be used only for Sakura Arms content
- **Using a commercial print service** to produce goods for distribution

## Credit — Required 📝

All published works using these assets MUST include:

```
ふるよにコモンズ/BakaFire,TOKIAME
```

And a link to: https://main-bakafire.ssl-lolipop.jp/furuyoni/na/rule.html

## Game Data vs. Image Assets

**The image files in this pack belong to BakaFire and TOKIAME.** They are covered by the terms above and must not be redistributed.

**Our JSON card database is a separate work.** It is hand-transcribed game data — card names, stats, ranges, damage, costs, and mechanical text — extracted through our own labor. This data is published under open terms as a gift to the community, to help build tools, deck builders, simulators, and fan projects.

Why this is okay:
- Game mechanics, numbers, and rules are not copyrightable — they are facts and functional systems, not creative expression.
- Our transcription is transformative: a new format for a new purpose (programmatic access, not reproduction of the original work).
- This follows the established community precedent of every major card game database (Scryfall, YGOPRODeck, etc.).

## Our Gratitude 🙏

Sakura Arms is the creation of **BakaFire** with art by **TOKIAME**. It is a brilliant, elegant dueling game that deserves a wider audience. This project is built out of love for that game.

- **We are not monetizing anything.** This is a free gift to the community.
- **We encourage purchasing a physical set.** Cards in hand is the real experience. Support the creators who made this game.
- **We hope this work expands the player base** and brings more people to the table — literally and digitally.

If you enjoy what we've built, please buy Sakura Arms from [Level 99 Games](https://www.level99store.com/) (EN) or [BakaFire Party](https://main-bakafire.ssl-lolipop.jp/furuyoni/) (JP).

## Setup

This directory contains a download script, **not the images themselves**.
The images are excluded via `.gitignore` to comply with the no-redistribution clause.

```bash
./setup.sh
```

This will download and extract the commons into this directory.
From there, use the images according to the terms above.

Our game-data JSON (if present in the parent project) is published under open terms and is free for the community to use, modify, and build upon — no restrictions, no attribution required (though it's always appreciated).

## Notes

- The original 「ふるよにコモンズ」(for 第二幕/Second Act) has been discontinued; all contents are now under 新幕ふるよにコモンズ.
- The "petit" version is a subset with smaller images, created 2021-12-04 for lighter use cases.
- For simulators/network tools: notify BakaFire before publishing (tracking only, not permission).
- Color adjustments to area icons (領域アイコン) and sakura crystals (桜花結晶) are explicitly allowed — the only exception to the no-modification rule.