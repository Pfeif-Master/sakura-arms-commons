#!/usr/bin/env python3
"""Index an extracted official BakaFire pack into a machine-readable manifest.

Replaces the lost unpacker, whose known fault was that it only picked up deck
cards and silently skipped the SET-ASIDE cards — the glossary's term for the
board-side extras, also called "Bonus Cards" — along with the challenge cards,
the goddess boards and the shared board tokens.
That omission is why Raira A1's Storm card never reached the catalog or the UI,
and why Megumi's Field and the Wind/Thunder gauge markers have no art in the
client despite shipping in the pack (BUGLOG #21/#24/#27, duel 2026-07-27).

This tool INDEXES; it never copies, renames or rewrites art. BakaFire images are
non-redistributable (vendor/sakura-commons/USAGE.md) — the manifest records
filenames and classifications so catalogs can reference them, while the bytes
stay wherever `setup.sh` put them.

Run `./setup.sh` first — it downloads the official pack and extracts it to
`furuyoni_commons_na/` beside this repo's root, which is where `--pack`
defaults to. This tool does no downloading and no extracting; it reads what
setup.sh already unpacked.

Usage:
    python scripts/unpack_bakafire.py                      # uses ./furuyoni_commons_na
    python scripts/unpack_bakafire.py --out manifest.json
    python scripts/unpack_bakafire.py --goddess raira --summary
    python scripts/unpack_bakafire.py --pack /elsewhere/furuyoni_commons_na

Manifest shape:
    {
      "edition": "NA",
      "counts": {...},
      "goddesses": {
        "raira": {
          "number": 12,
          "variants": {
            "A1": {
              "deck":      {"N2": [{"file": ..., "revision": "s6"}, ...], ...},
              "set_aside": {"st": [...]}          <-- "Bonus Cards" in the glossary
            }
          },
          "boards": [...], "challenge": [...], "tarots": [...], "chibi": [...]
        }
      },
      "shared": {"board_token": [...], "cardback": [...], "area": [...], ...}
    }

Every card lists ALL its prints, base and revision, deliberately unsorted by
suffix: per sakura-commons/README.md ("The Revert Gotcha") a season reversion
can restore the unsuffixed print as current (Thallya O N-2, Yukihi O N-2,
Shisui O S-1), so `_s10` is not a "newest" marker and this tool refuses to
pick a winner. Choosing the live print is a curation decision made against the
wiki Season Update Changelog.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

COMMONS_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PACK = COMMONS_ROOT / "furuyoni_commons_na"

# na_<NN>_<goddess>_<rest>.png — `rest` carries variant, kind, code, revision.
CARD_RE = re.compile(r"^na_(?P<num>\d+)_(?P<goddess>[a-z0-9]+)_(?P<rest>.+)$")
# Print labels that may trail a card code. Season suffixes (`s6`, `s10_2`) sit
# alongside non-season labels seen in the NA pack: `rework` (Saine/Tokoyo A1),
# `az` (Innealra formations), `w` (Kanawe). None of these is a recency ranking
# — see the Revert Gotcha note in the module docstring.
REV = r"(?:s\d+(?:_\d+)?|rework|az|w)"
# Deck cards: <variant>_<n|s|p>_<code>[_<rev>]
DECK_RE = re.compile(
    r"^(?P<variant>[a-z][a-z0-9]*)_(?P<kind>[nsp])_(?P<code>\d+(?:_ex\d+)?)"
    rf"(?:_(?P<rev>{REV}))?$"
)
# Set-Aside ("Bonus") cards: <variant>_<tag>[_<code>][_<rev>] where tag is not
# a deck kind — st (storm), tf (transform), cp/mp (oboro), di (dive), t, f, ...
# The tag may carry its code inline (`di1`, `di2`) as well as separated.
REF_RE = re.compile(
    r"^(?P<variant>[a-z][a-z0-9]*)_(?P<tag>[a-z]{1,3}\d*)(?:_(?P<code>\d+))?"
    rf"(?:_(?P<rev>{REV}))?$"
)

VARIANT_DISPLAY = {"o": "O", "a1": "A1", "a2": "A2", "aa1": "AA1",
                   "o1": "O1", "o2": "O2", "o3": "O3"}


def norm_variant(raw: str) -> str:
    return VARIANT_DISPLAY.get(raw, raw.upper())


def entry(path: Path, pack_root: Path, rev: str | None = None) -> dict:
    return {"file": path.name,
            "path": str(path.relative_to(pack_root)),
            "revision": rev}


def index_pack(pack_root: Path) -> dict:
    goddesses: dict[str, dict] = {}
    shared: dict[str, list] = defaultdict(list)
    unclassified: list[str] = []

    def goddess(name: str, num: str | None = None) -> dict:
        g = goddesses.setdefault(name, {
            "number": int(num) if num is not None else None,
            "variants": {}, "boards": [], "challenge": [],
            "tarots": [], "chibi": [],
        })
        if g["number"] is None and num is not None:
            g["number"] = int(num)
        return g

    def variant(g: dict, v: str) -> dict:
        return g["variants"].setdefault(v, {"deck": {}, "set_aside": {}})

    for path in sorted(pack_root.rglob("*.png")):
        rel = path.relative_to(pack_root)
        parent = rel.parent.name
        name = path.stem

        if parent == "chibi":
            gname = name[3:] if name.startswith("sd_") else name
            goddess(gname.split("_")[0])["chibi"].append(entry(path, pack_root))
            continue
        if parent == "megami":
            goddess(name.split("_")[0])["boards"].append(entry(path, pack_root))
            continue
        if parent == "tarots":
            parts = name.split("_")          # tarot_12_raira_a1 | tarot_01
            gname = parts[2] if len(parts) > 2 else None
            (goddess(gname)["tarots"] if gname else shared["tarots"]).append(
                entry(path, pack_root))
            continue
        if parent in ("board_token", "poster", "package_logo", "others", "trpg"):
            shared[parent].append(entry(path, pack_root))
            continue

        m = CARD_RE.match(name)
        if not m:
            (shared["cardback"] if name.startswith("cardback")
             else shared.setdefault(parent or "misc", [])).append(
                entry(path, pack_root))
            continue

        g = goddess(m.group("goddess"), m.group("num"))
        rest = m.group("rest")

        if parent == "megami_challenge":
            g["challenge"].append(entry(path, pack_root))
            continue

        dm = DECK_RE.match(rest)
        if dm:
            v = variant(g, norm_variant(dm.group("variant")))
            code = f"{dm.group('kind').upper()}{dm.group('code').upper()}"
            v["deck"].setdefault(code, []).append(
                entry(path, pack_root, dm.group("rev")))
            continue

        rm = REF_RE.match(rest)
        if rm:
            v = variant(g, norm_variant(rm.group("variant")))
            tag = rm.group("tag") + (rm.group("code") or "")
            v["set_aside"].setdefault(tag, []).append(
                entry(path, pack_root, rm.group("rev")))
            continue

        unclassified.append(str(rel))

    counts = {
        "goddesses": len(goddesses),
        "deck_cards": sum(len(v["deck"]) for g in goddesses.values()
                          for v in g["variants"].values()),
        "set_aside_cards": sum(len(v["set_aside"]) for g in goddesses.values()
                               for v in g["variants"].values()),
        "challenge": sum(len(g["challenge"]) for g in goddesses.values()),
        "boards": sum(len(g["boards"]) for g in goddesses.values()),
        "shared": sum(len(v) for v in shared.values()),
        "unclassified": len(unclassified),
    }
    return {"edition": "NA", "pack_root": str(pack_root), "counts": counts,
            "goddesses": goddesses, "shared": dict(shared),
            "unclassified": unclassified}


def print_summary(man: dict, only: str | None) -> None:
    c = man["counts"]
    print(f"pack: {man['pack_root']}")
    print(f"  {c['goddesses']} goddesses | {c['deck_cards']} deck cards | "
          f"{c['set_aside_cards']} set-aside (bonus) cards")
    print(f"  {c['challenge']} challenge | {c['boards']} boards | "
          f"{c['shared']} shared | {c['unclassified']} unclassified\n")
    for gname, g in sorted(man["goddesses"].items()):
        if only and gname != only:
            continue
        refs = {v: d["set_aside"] for v, d in g["variants"].items() if d["set_aside"]}
        if not (only or refs):
            continue
        print(f"  {gname} (#{g['number']})")
        for v, data in sorted(g["variants"].items()):
            bits = [f"{len(data['deck'])} deck"]
            if data["set_aside"]:
                bits.append("SET-ASIDE: " + ", ".join(
                    f"{tag}×{len(files)}" for tag, files in sorted(data["set_aside"].items())))
            print(f"    {v}: {'; '.join(bits)}")
        if g["challenge"]:
            print(f"    challenge: {len(g['challenge'])}")
        print()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pack", type=Path, default=DEFAULT_PACK,
                    help=f"extracted pack root (default: {DEFAULT_PACK.name}/, "
                         "as produced by ./setup.sh)")
    ap.add_argument("--out", type=Path, help="write the manifest JSON here")
    ap.add_argument("--goddess", help="summarise only this goddess id")
    ap.add_argument("--summary", action="store_true",
                    help="print a human summary (default when --out is absent)")
    args = ap.parse_args()

    if not args.pack.is_dir():
        print(f"pack not found: {args.pack}\n"
              "  run ./setup.sh first — it downloads and extracts the official\n"
              "  BakaFire pack (images are never committed; see USAGE.md)",
              file=sys.stderr)
        return 2

    manifest = index_pack(args.pack)
    if not manifest["goddesses"]:
        print(f"no goddess art found under {args.pack}", file=sys.stderr)
        return 2

    if args.out:
        args.out.write_text(json.dumps(manifest, indent=2, ensure_ascii=False),
                            encoding="utf-8")
        print(f"wrote {args.out} "
              f"({manifest['counts']['set_aside_cards']} set-aside cards indexed)")
    if args.summary or not args.out:
        print_summary(manifest, args.goddess)
    if manifest["unclassified"]:
        print(f"note: {len(manifest['unclassified'])} file(s) unclassified "
              f"(first: {manifest['unclassified'][0]})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
