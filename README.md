# Sakura Commons — NA S10-2

**Target release:** NA (New Act / 新幕), **S10-2** — the final January 2026 patch.
This is the complete card database for all 26 NA goddesses, curated as
machine-readable JSON catalogs.

---

## What's Here

Each goddess gets her own directory under [`goddesses/`](goddesses/) containing:

### Card Data (Primary Product)

One JSON file **per variant** — `O.json` (Original), `A1.json` (Alternate 1),
`A2.json` (Alternate 2), plus any special variants (`AA1`, `O1`/`O2`/`O3`).

These JSON files are the **primary product** of this repo: transcribed
English card data — names, stats, ranges, damage, costs, and mechanical text —
published as a free gift to the community.

### Goddess Rules (Supplement)

Each goddess directory also contains a named rules catalog — for example,
`goddesses/yurina/yurina.json`. It provides machine-readable documentation for
that goddess's unique mechanics and setup (such as Yurina's Resolve or
Chikage's Poison). Its `variants` array indexes every playable pool with a
selection-facing `strategy` note: use it to explain the default game plan and
how each alternate changes it before deck construction.

---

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

---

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

**Card names for Akina and Shisui** use Shen's S9-2 Google Sheet per community
request, overriding the Cinnabar wiki names.

---

### Community terminology refinement — Akina

Per a request from community member **Em**, Akina’s `投資券` (*tōshi-ken*) is
called an **Investment-Slip** when referring to the card-object. The suffix
`券` denotes a ticket, certificate, coupon, or slip; simply calling that object
an “Investment” conflates it with the action/keyword.

The catalog uses **Investment-Slip** as a single hyphenated keyword (and JSON
keyword value), matching its use in the Akina rules. This keeps the keyword a
single token while distinguishing it from the action to invest.

---

## Card Image Revisions — The "Revert" Gotcha

Some cards have **revision-suffixed** image files (e.g. `_s8_2`, `_s9_5`, `_s10`)
alongside their unsuffixed base. The suffix usually identifies a newer print —
but you **cannot** assume "newest suffix wins."

When the [Season Update Changelog](https://sakura-arms.fandom.com/wiki/Season_Update_Changelog)
says a card was **"reverted to original version,"** the unsuffixed base file is
current and any revision-suffixed copy is **stale**.

### Known reverts (current through S10-2)

| Goddess | Card | Revert Season | Stale Suffix | Current File |
|---------|------|--------------|-------------|--------------|
| Thallya | O N-2 | S10 (Apr 2025) | `_s9_5` | `na_11_thallya_o_n_2.png` |
| Yukihi | O N-2 | S9 (Dec 2023) | `_s8_2` | `na_06_yukihi_o_n_2.png` |
| Shisui | O S-1 | S9 (Dec 2023) | `_s8_2` | `na_24_shisui_o_s_1.png` |

### How to check

1. Scan the changelog for "reverted to original version."
2. If a card appears, inspect its `image_file` in the JSON — it must point to
   the unsuffixed base, not a revision file.
3. Partial reverts (e.g. "reverted back to only more" on Akina O N-2) do
   **not** follow this rule — the newest suffix still wins for those.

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
  - [x] O
  - [x] A1
  - [x] A2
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
