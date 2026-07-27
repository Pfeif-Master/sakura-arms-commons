#!/usr/bin/env python3
"""Report card art present in the official BakaFire pack but absent from the
sakura-commons catalogs.

WHY THIS EXISTS (BUGLOG #21/#24/#27, duel 2026-07-27). The commons catalogs are
a transcription of the community wiki's card TABLES, not an extraction from the
BakaFire pack. Those tables list deck cards only, so every board-side reference
card was silently absent from the catalog while its art sat in the pack all
along — Raira A1's Storm card (`na_12_raira_a1_st_s6.png`) most visibly, which
made Raira A1 close to unplayable because the player could not read the ability
list they were being asked to spend gauge on.

Nothing detected that, because nothing ever compared the two sides. This does.
It is a REPORT, not a fixer: it never edits catalogs and never copies art
(BakaFire images are non-redistributable — see vendor/sakura-commons/USAGE.md).

Run `./setup.sh` first; `--pack` and `--catalog` both default to this repo.

Usage:
    python scripts/audit_catalog_coverage.py                # audit everything
    python scripts/audit_catalog_coverage.py --goddess raira
    python scripts/audit_catalog_coverage.py --strict        # exit 1 on gaps

CAVEAT ON REVISION SUFFIXES — do not "fix" a reported gap by sorting. Per
README.md ("The Revert Gotcha"), `_s9_5` / `_s10` / `_s10_2` are
NOT a sort key: a season reversion can make the unsuffixed print current again
(Thallya O N-2, Yukihi O N-2, Shisui O S-1). This tool deliberately reports the
whole family for a card and refuses to guess which print is live.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

COMMONS_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG_ROOT = COMMONS_ROOT / "goddesses"
DEFAULT_PACK = COMMONS_ROOT / "furuyoni_commons_na"

# na_<NN>_<goddess>_<variant>_<kind>_<code>[_<suffix>].png — `kind` is n/s/p for
# deck cards and anything else (st, tf, cp, mp, di, t, f, ...) for the
# board-side components the wiki tables never listed.
CARD_FILE_RE = re.compile(
    r"^na_(?P<num>\d+)_(?P<goddess>[a-z0-9]+)_(?P<rest>.+)\.png$"
)
DECK_KIND_RE = re.compile(r"_(?P<kind>[nsp])_(?P<code>\d+)(?:_(?P<suffix>.+))?$")


def load_catalog_images(catalog_root: Path) -> dict[str, set[str]]:
    """goddess id -> every image_file its variants reference."""
    by_goddess: dict[str, set[str]] = defaultdict(set)
    for path in sorted(catalog_root.glob("*/*.json")):
        goddess = path.parent.name
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"  ! unreadable catalog {path}: {exc}", file=sys.stderr)
            continue
        for card in data.get("cards", []) or []:
            image = card.get("image_file")
            if image:
                by_goddess[goddess].add(image)
    return by_goddess


def pack_images(pack_root: Path) -> list[Path]:
    """Every goddess-card PNG in the pack, across all component directories."""
    na = pack_root / "furuyoni_na"
    search_root = na if na.is_dir() else pack_root
    return sorted(p for p in search_root.rglob("*.png") if p.name.startswith("na_"))


REVISION_RE = re.compile(r"_s\d+(?:_\d+)?$")


def family(name: str) -> str:
    """Filename with any revision suffix stripped — `na_x_o_n_6_s9_5.png` and
    `na_x_o_n_6.png` are prints of the SAME card and share a family."""
    stem = name[:-4] if name.endswith(".png") else name
    while True:
        stripped = REVISION_RE.sub("", stem)
        if stripped == stem:
            return stem
        stem = stripped


def classify(name: str) -> tuple[str | None, str]:
    """(goddess, kind) — kind is "deck" or the raw component tag."""
    m = CARD_FILE_RE.match(name)
    if not m:
        return None, "unknown"
    rest = m.group("rest")
    return m.group("goddess"), "deck" if DECK_KIND_RE.search("_" + rest) else "reference"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", type=Path, default=DEFAULT_PACK,
                    help=f"extracted NA pack (default: {DEFAULT_PACK.name}/, "
                         "as produced by ./setup.sh)")
    ap.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG_ROOT,
                    help=f"commons goddesses/ dir (default: {DEFAULT_CATALOG_ROOT})")
    ap.add_argument("--goddess", help="restrict the report to one goddess id")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 when any art is uncatalogued (for CI)")
    args = ap.parse_args()

    if not args.pack.is_dir():
        print(f"pack not found: {args.pack}\n"
              "  run ./setup.sh first — it downloads and extracts the pack",
              file=sys.stderr)
        return 2
    if not args.catalog.is_dir():
        print(f"catalog not found: {args.catalog}", file=sys.stderr)
        return 2

    catalog = load_catalog_images(args.catalog)
    known = {img for imgs in catalog.values() for img in imgs}
    known_families = {family(img) for img in known}
    images = pack_images(args.pack)
    if not images:
        print(f"no na_*.png found under {args.pack}", file=sys.stderr)
        return 2

    missing: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    counted = 0
    for path in images:
        goddess, kind = classify(path.name)
        if goddess is None:
            continue
        if args.goddess and goddess != args.goddess:
            continue
        counted += 1
        if path.name in known:
            continue
        # An uncatalogued file whose FAMILY is catalogued is just a print the
        # curator did not select — expected, and not a coverage gap. Only a
        # family with no catalogued print at all means a missing card.
        bucket = kind if family(path.name) not in known_families else "alt_print"
        missing[goddess][bucket].append(path.name)

    print(f"pack:    {args.pack}")
    print(f"catalog: {args.catalog}")
    print(f"scanned {counted} goddess PNGs; catalog references {len(known)} files\n")

    if not missing:
        print("No uncatalogued art. ✓")
        return 0

    LABELS = {
        "reference": "MISSING reference/token card",
        "deck": "MISSING deck card",
        "alt_print": "alternate print, not selected (informational)",
    }
    gaps = {g: {k: v for k, v in kinds.items() if k != "alt_print"}
            for g, kinds in missing.items()}
    gaps = {g: k for g, k in gaps.items() if k}
    ref_total = sum(len(kinds.get("reference", [])) for kinds in gaps.values())
    deck_total = sum(len(kinds.get("deck", [])) for kinds in gaps.values())
    alt_total = sum(len(kinds.get("alt_print", [])) for kinds in missing.values())

    print(f"COVERAGE GAPS: {ref_total} reference/token, {deck_total} deck card(s) "
          f"across {len(gaps)} goddess(es)")
    print(f"(plus {alt_total} alternate print(s) of already-catalogued cards)\n")

    for goddess in sorted(missing):
        shown = {k: v for k, v in missing[goddess].items()
                 if k != "alt_print" or args.goddess}
        if not shown:
            continue
        print(f"  {goddess}")
        for kind in sorted(shown):
            names = sorted(shown[kind])
            print(f"    [{LABELS.get(kind, kind)}] {len(names)}")
            for name in names:
                print(f"      {name}")
        print()

    print("Reminder: revision suffixes are NOT a sort key — check the Season\n"
          "Update Changelog for 'reverted to original version' before deciding\n"
          "which print is current (README.md, The Revert Gotcha).")
    return 1 if args.strict else 0


if __name__ == "__main__":
    raise SystemExit(main())
