"""scripts/unpack_bakafire.py — the filename grammar.

The lost unpacker's fault was skipping bonus/reference components, so these
tests exist mainly to pin THAT down: a board-side card must be classified as
`reference`, never dropped and never mistaken for a deck card. A synthetic pack
keeps this independent of any local BakaFire download.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from unpack_bakafire import index_pack  # noqa: E402

FILES = [
    # deck cards, with and without print labels
    "furuyoni_na/cards/na_12_raira_o_n_1.png",
    "furuyoni_na/cards/na_12_raira_o_n_1_s2.png",
    "furuyoni_na/cards/na_12_raira_a1_n_2_s6.png",
    "furuyoni_na/cards/na_12_raira_o_s_3_ex1.png",
    "furuyoni_na/cards/na_02_saine_a1_n_1_rework.png",
    "furuyoni_na/cards/na_20_kanawe_o_p_1_w.png",
    # bonus / board-side components — the whole point
    "furuyoni_na/cards/na_12_raira_a1_st.png",
    "furuyoni_na/cards/na_12_raira_a1_st_s6.png",
    "furuyoni_na/cards/na_17_hatsumi_a1_di1.png",
    "furuyoni_na/cards/na_11_thallya_o_tf_1.png",
    "furuyoni_na/cards/na_26_innealra_o1_f_1_az.png",
    # non-card sections
    "furuyoni_na/board_token/fujin_1x.png",
    "furuyoni_na/board_token/soil_board.png",
    "furuyoni_na/megami_challenge/na_12_raira_storm.png",
    "furuyoni_na/tarots/tarot_12_raira_a1.png",
    "megami/raira_a1.png",
    "chibi/sd_raira.png",
]


def _pack(tmp_path: Path) -> Path:
    root = tmp_path / "furuyoni_commons_na"
    for rel in FILES:
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"\x89PNG\r\n\x1a\n")
    return root


def test_bonus_cards_are_indexed_not_dropped(tmp_path):
    """The lost unpacker's exact fault: board-side cards silently skipped."""
    man = index_pack(_pack(tmp_path))
    assert man["unclassified"] == []

    raira_a1 = man["goddesses"]["raira"]["variants"]["A1"]
    assert "st" in raira_a1["reference"], "Raira A1's Storm card must be indexed"
    # both prints kept, and the tool does not pick a winner
    revs = sorted(e["revision"] or "" for e in raira_a1["reference"]["st"])
    assert revs == ["", "s6"]

    # Component keys are tag+code, whether the code is inline (`di1`) or
    # separated (`tf_1` -> "tf1"). Raira's Storm has no code, so it stays "st".
    assert "di1" in man["goddesses"]["hatsumi"]["variants"]["A1"]["reference"]
    assert "tf1" in man["goddesses"]["thallya"]["variants"]["O"]["reference"]
    assert "f1" in man["goddesses"]["innealra"]["variants"]["O1"]["reference"]


def test_deck_cards_keep_every_print_and_are_not_reference(tmp_path):
    man = index_pack(_pack(tmp_path))
    raira = man["goddesses"]["raira"]["variants"]

    revs = sorted(e["revision"] or "" for e in raira["O"]["deck"]["N1"])
    assert revs == ["", "s2"]           # base + revision both retained
    assert raira["O"]["reference"] == {}  # deck cards never land in reference
    assert "S3_EX1" in raira["O"]["deck"]

    # non-season print labels are revisions, not separate cards
    assert sorted(man["goddesses"]["saine"]["variants"]["A1"]["deck"]) == ["N1"]
    assert man["goddesses"]["kanawe"]["variants"]["O"]["deck"]["P1"][0]["revision"] == "w"


def test_non_card_sections_are_separated(tmp_path):
    man = index_pack(_pack(tmp_path))
    shared = {e["file"] for e in man["shared"]["board_token"]}
    assert {"fujin_1x.png", "soil_board.png"} <= shared

    raira = man["goddesses"]["raira"]
    assert [e["file"] for e in raira["challenge"]] == ["na_12_raira_storm.png"]
    assert [e["file"] for e in raira["boards"]] == ["raira_a1.png"]
    assert [e["file"] for e in raira["chibi"]] == ["sd_raira.png"]
    assert [e["file"] for e in raira["tarots"]] == ["tarot_12_raira_a1.png"]
    assert raira["number"] == 12


def test_counts_report_bonus_separately(tmp_path):
    counts = index_pack(_pack(tmp_path))["counts"]
    assert counts["reference_cards"] == 4  # st, di1, tf, f
    assert counts["unclassified"] == 0
    assert counts["challenge"] == 1
