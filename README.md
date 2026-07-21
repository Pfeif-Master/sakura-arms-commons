# Sakura Commons — NA S10-2

**Target release:** NA (New Act / 新幕), **S10-2** — the final January 2026 patch.
This is the complete card database for all 26 NA goddesses, curated as
machine-readable JSON catalogs.

---

## What's Here

Each goddess gets her own directory under [`goddesses/`](goddesses/) containing
one JSON file **per variant** — `O.json` (Original), `A1.json` (Alternate 1),
`A2.json` (Alternate 2), plus any special variants (`AA1`, `O1`/`O2`/`O3`).

These JSON files are the **primary product** of this repo: transcribed
English card data — names, stats, ranges, damage, costs, and mechanical text —
published as a free gift to the community.

### Where Do the Cards Come From?

Card images come from the **official BakaFire resource pack** and **must be
downloaded locally** — they are **not** committed to this repo (per the
no-redistribution clause in the commons license).

A setup script is provided to handle this for you:

```bash
./setup.sh
```

This fetches and extracts the NA (New Act) and Petit packs. See
[`USAGE.md`](USAGE.md) for the full license terms, usage rules, and
attribution requirements.

### Where Do the Translations Come From?

English card text is sourced from the **community wiki**, whose live card tables
were current through NA S10-2 when this catalog was retrieved, with
deep gratitude to the wiki translators **Shen** and **Cinnabar** for their
foundational work:

> https://sakura-arms.fandom.com/

The 19 cards changed in S10 and S10-2 (plus Innealra and her three variants)
received targeted current-print checks with **AI assistance**. This is a
validation pass over the live Wiki import, not a blanket machine overlay from
an assumed S9-2 snapshot. The review register lives at:

> [`rules/S10_S10_2_TRANSLATION_GAP.md`](rules/S10_S10_2_TRANSLATION_GAP.md)

---

## Goddess Audit — AI Reviewed Second Targeted Pass

- Akina:
  - [ ] O
- Chikage:
  - [ ] O
  - [ ] A1
- Hagane:
  - [ ] O
  - [ ] A1
- Hatsumi:
  - [ ] O
  - [ ] A1
- Himika:
  - [x] O
  - [x] A1
- Honoka:
  - [ ] O
  - [ ] A1
- Innealra:
  - [ ] O1
  - [ ] O2
  - [ ] O3
- Kamuwi:
  - [ ] O
- Kanawe:
  - [ ] O
- Korunu:
  - [ ] O
- Kururu:
  - [ ] O
  - [ ] A1
  - [ ] A2
- Megumi:
  - [x] O
- Misora:
  - [ ] O
- Mizuki:
  - [ ] O
- Oboro:
  - [ ] O
  - [ ] A1
  - [ ] A2
- Raira:
  - [x] O
  - [x] A1
- Renri:
  - [ ] O
  - [ ] A1
- Saine:
  - [x] O
  - [x] A1
  - [x] A2
- Shinra:
  - [ ] O
  - [ ] A1
- Shisui:
  - [ ] O
- Thallya:
  - [ ] O
  - [ ] A1
- Tokoyo:
  - [x] O
  - [x] A1
  - [x] A2
- Utsuro:
  - [ ] O
  - [ ] A1
- Yatsuha:
  - [ ] O
  - [ ] A1
  - [ ] AA1
- Yukihi:
  - [ ] O
  - [ ] A1
- Yurina:
  - [x] O
  - [ ] A1
  - [ ] A2

---

## Goddess Audit — Human Reviewed

- Akina:
  - [ ] O
- Chikage:
  - [ ] O
  - [ ] A1
- Hagane:
  - [ ] O
  - [ ] A1
- Hatsumi:
  - [ ] O
  - [ ] A1
- Himika:
  - [ ] O
  - [ ] A1
- Honoka:
  - [ ] O
  - [ ] A1
- Innealra:
  - [ ] O1
  - [ ] O2
  - [ ] O3
- Kamuwi:
  - [ ] O
- Kanawe:
  - [ ] O
- Korunu:
  - [ ] O
- Kururu:
  - [ ] O
  - [ ] A1
  - [ ] A2
- Megumi:
  - [ ] O
- Misora:
  - [ ] O
- Mizuki:
  - [ ] O
- Oboro:
  - [ ] O
  - [ ] A1
  - [ ] A2
- Raira:
  - [ ] O
  - [ ] A1
- Renri:
  - [ ] O
  - [ ] A1
- Saine:
  - [ ] O
  - [ ] A1
  - [ ] A2
- Shinra:
  - [ ] O
  - [ ] A1
- Shisui:
  - [ ] O
- Thallya:
  - [ ] O
  - [ ] A1
- Tokoyo:
  - [ ] O
  - [ ] A1
  - [ ] A2
- Utsuro:
  - [ ] O
  - [ ] A1
- Yatsuha:
  - [ ] O
  - [ ] A1
  - [ ] AA1
- Yukihi:
  - [ ] O
  - [ ] A1
- Yurina:
  - [ ] O
  - [ ] A1
  - [ ] A2

> **Note:** The repo owner (`hunter_cat`) does not have the language
> background to perform the human review of these translations. Pull
> requests from translators and native speakers are warmly welcomed.
