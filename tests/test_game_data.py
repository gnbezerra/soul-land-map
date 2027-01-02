"""Tests for tools/game_tables.py and tools/game_data.py.

Run with: python -m unittest discover -s tests

The game folder is made up: a few .xc tables written by encode_table() below (the inverse of the reader) in a
temporary directory, so the tests need neither the game nor the real CSVs. The command line runs with --root
on a temporary project.
"""
import csv
import json
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import game_data  # noqa: E402
from game_tables import FormatError, GameFiles, parse_table  # noqa: E402

TOOL = REPO / "tools" / "game_data.py"
SCENE = 9


# ------------------------------------------------------------------------------------------ .xc writer

def encode_value(v):
    if isinstance(v, bool) or isinstance(v, int):
        v = int(v)
        if v == 0:
            return b"\x00"
        n = (v if v > 0 else ~v).bit_length() // 8 + 1  # signed: room for the sign bit
        return bytes([n if n <= 4 else n + 4]) + v.to_bytes(n, "big", signed=True)
    if isinstance(v, float):
        return b"\x05" + struct.pack(">f", v)
    if isinstance(v, list):
        return (b"\x07" if len(v) == 2 else b"\x08") + struct.pack(f">{len(v)}f", *v)
    data = v.encode("utf-8")
    if not data:
        return b"\x06"
    if len(data) > 127:
        return b"\x26" + len(data).to_bytes(2, "big") + data
    return b"\x16" + bytes([len(data)]) + data


def encode_table(columns, rows):
    """columns: [(name, type)]; rows: [dict]."""
    header = b"".join(encode_value(x) for x in [f"desc {n}" for n, _ in columns] + [t for _, t in columns]
                      + [n for n, _ in columns])
    body = b""
    for row in rows:
        values = b"".join(encode_value(row.get(n, 0 if t in ("int", "bool") else "")) for n, t in columns)
        body += (len(values) + 2).to_bytes(2, "big") + values
    data = header + body
    return b"LRGB" + struct.pack(">6I", len(columns), len(rows) + 3, 0, 0, 0, len(body)) + data


def cols(spec):
    return [tuple(c.split(":")) if ":" in c else (c, "int") for c in spec.split()]


# ------------------------------------------------------------------------------------------- fixture

def npc(npc_id, x, y, script="TreasureBox", height=10.0, scene=SCENE):
    return {"SceneID": scene, "NpcID": npc_id, "Script": script, "BornPos": [x - 512.0, height, y - 512.0]}


TABLES = {
    # Push differs from the panel's milestones (scene_explore_reward), as in Xing Dou Great Forest.
    "scene_explore_control": (cols("Id Name:string ExploreValueMax RewardId Push:string"),
                              [{"Id": SCENE, "Name": "MapName9", "ExploreValueMax": 300, "RewardId": 7,
                                "Push": "10;20;99"}]),
    "scene_explore_reward": (cols("Id RewardId Level ExploreValue"), [
        {"Id": 1, "RewardId": 7, "Level": 2, "ExploreValue": 20}, {"Id": 2, "RewardId": 7, "Level": 1, "ExploreValue": 10},
        {"Id": 3, "RewardId": 7, "Level": 3, "ExploreValue": 30}, {"Id": 4, "RewardId": 8, "Level": 1, "ExploreValue": 5},
    ]),
    "map_position": (cols("Id MapMaxPos:vector2 MapDetailPictureSize:vector2 MapDetailPictureMultiple:float "
                          "MapDetailPicturePosition:vector2"),
                     [{"Id": SCENE, "MapMaxPos": [1024.0, 1024.0], "MapDetailPictureSize": [4096.0, 4096.0],
                       "MapDetailPictureMultiple": 0.25, "MapDetailPicturePosition": [23.0, -46.0]}]),
    "scene_explore": (cols("Id exploreId SceneId Type ShowType NpcId:string ExploreValue NoteId"), [
        # Chests of "Lake Chest One", listed in reverse to check the order follows the table rows.
        {"Id": 1, "SceneId": SCENE, "Type": 1, "ShowType": 1, "NpcId": "box_a", "NoteId": 101},
        {"Id": 2, "SceneId": SCENE, "Type": 1, "ShowType": 1, "NpcId": "box_b", "NoteId": 101},
        {"Id": 3, "SceneId": SCENE, "Type": 1, "ShowType": 1, "NpcId": "box_g", "NoteId": 102},
        {"Id": 4, "SceneId": SCENE, "Type": 1, "ShowType": 1, "NpcId": "box_orphan", "NoteId": 199},
        {"Id": 5, "SceneId": SCENE, "Type": 1, "ShowType": 2, "NpcId": "box_coop", "NoteId": 110},
        {"Id": 6, "SceneId": SCENE, "Type": 1, "ShowType": 2, "NpcId": "box_frost", "NoteId": 111},
        {"Id": 7, "SceneId": SCENE, "Type": 1, "ShowType": 2, "NpcId": "box_boss", "NoteId": 112},
        {"Id": 8, "SceneId": SCENE, "Type": 2, "ShowType": 3, "NpcId": "2009001_1", "NoteId": 0},
        {"Id": 9, "SceneId": SCENE, "Type": 2, "ShowType": 3, "NpcId": "2009001_2", "NoteId": 0},
        {"Id": 10, "SceneId": SCENE, "Type": 2, "ShowType": 3, "NpcId": "2009001_3", "NoteId": 0},
        {"Id": 11, "SceneId": SCENE, "Type": 3, "ShowType": 6, "NpcId": "tp_1", "NoteId": 301},
        {"Id": 12, "SceneId": SCENE, "Type": 7, "ShowType": 5, "NpcId": "1", "NoteId": 701},
        {"Id": 13, "SceneId": SCENE, "Type": 7, "ShowType": 5, "NpcId": "2", "NoteId": 702},
        {"Id": 14, "SceneId": SCENE, "Type": 1, "ShowType": 1, "NpcId": "box_tang", "NoteId": 103},
        {"Id": 15, "SceneId": 5, "Type": 1, "ShowType": 1, "NpcId": "box_other_scene", "NoteId": 101},
        {"Id": 16, "SceneId": SCENE, "Type": 1, "ShowType": 2, "NpcId": "box_odd", "NoteId": 113},
    ]),
    "scene_explore_note": (cols("Id Type ShowType Scene Order NoteName:string NoteDesc:string"), [
        {"Id": 101, "Order": 2, "NoteName": "N101", "NoteDesc": "D101"},
        {"Id": 102, "Order": 1, "NoteName": "N102", "NoteDesc": "D102"},
        {"Id": 103, "Order": 3, "NoteName": "N103", "NoteDesc": "D103"},
        {"Id": 110, "Order": 4, "NoteName": "N110"},
        {"Id": 111, "Order": 5, "NoteName": "N111"},
        {"Id": 112, "Order": 6, "NoteName": "N112", "NoteDesc": "D112"},
        {"Id": 113, "Order": 6, "NoteName": "N113"},
        {"Id": 301, "Order": 7, "NoteName": "N301"},
        {"Id": 701, "Order": 8},
        {"Id": 702, "Order": 9},
    ]),
    "scene_static_npc": (cols("Id SceneID NpcID:string Script:string BornPos:vector3"), [
        npc("box_a", 100, 200), npc("box_b", 110.5, 210.4), npc("box_g", 300, 300),
        npc("box_orphan", 400, 400), npc("box_coop", 500, 500), npc("box_frost", 510, 510),
        npc("box_boss", 520, 520), npc("box_odd", 540, 540), npc("box_tang", 530, 530), npc("ts_trial", 600, 600, "ShowNpc"),
        npc("tp_1", 700, 700, "ShowNpc"), npc("meet_npc_1", 800, 800, "ShowNpc"),
        npc("meet_npc_2", 810, 790, "ShowNpc"), npc("npc_book_90101", 900, 900, "ShowNpc"),
        npc("box_a", 1, 1, scene=5),
        # Respawned chests: one where box_a stands, listed out of order to check the numbers give the index.
        npc("nd_Newactivitybox_normal_A_02", 150, 150, "ActivityTreasureBox"),
        npc("nd_Newactivitybox_normal_A_01", 100, 200, "ActivityTreasureBox"),
        npc("nd_Newactivitybox_good_B_01", 250, 250, "ActivityTreasureBox"),
        npc("nd_Newactivitybox_rare_A_01", 260, 260, "ActivityTreasureBox"),
    ]),
    "activity_explore_value": (cols("Id ActivityExploreId:string SceneId ExploreValue"), [
        {"Id": 1, "ActivityExploreId": "nd_Newactivitybox_normal_A_02", "SceneId": SCENE, "ExploreValue": 1},
        {"Id": 2, "ActivityExploreId": "nd_Newactivitybox_normal_A_01", "SceneId": SCENE, "ExploreValue": 1},
        {"Id": 3, "ActivityExploreId": "nd_Newactivitybox_good_B_01", "SceneId": SCENE, "ExploreValue": 1},
        {"Id": 4, "ActivityExploreId": "nd_Newactivitybox_rare_A_01", "SceneId": SCENE, "ExploreValue": 1},
        {"Id": 5, "ActivityExploreId": "nd_Newactivitybox_good_B_02", "SceneId": 5, "ExploreValue": 1},
    ]),
    "xuanyuhand_npc": (cols("Id:string Level EffectId EffectDisapperId"), [
        {"Id": "box_elsewhere", "Level": 1, "EffectId": 90223, "EffectDisapperId": 90225},
    ]),
    "operationunlock_box_npc": (cols("Id:string SearchArea:float"), [{"Id": "box_elsewhere", "SearchArea": 40.0}]),
    "operation_npc": (cols("Id:string Type ActivateCondParams:string"), []),
    "interactive_npc": (cols("Id NpcId:string TriggerRadius:float"), [
        {"Id": 1, "NpcId": "box_coop", "TriggerRadius": 2.0}]),
    "magic_pupil_npc": (cols("Id:string Level Type Guide"), [
        {"Id": "nd_Newactivitybox_normal_A_01", "Level": 1, "Type": 2, "Guide": 1},
        {"Id": "nd_Newactivitybox_normal_A_02", "Level": 1, "Type": 2, "Guide": 1},
        {"Id": "nd_Newactivitybox_good_B_01", "Level": 1, "Type": 2, "Guide": 1},
        {"Id": "box_a", "Level": 1, "Type": 1, "Guide": 1},
    ]),
    "box_npc": (cols("Id:string BoxType BoxRare"), [
        {"Id": "box_a", "BoxType": 5, "BoxRare": 1}, {"Id": "box_g", "BoxType": 8, "BoxRare": 1},
        {"Id": "box_tang", "BoxType": 5, "BoxRare": 2}, {"Id": "box_boss", "BoxType": 8, "BoxRare": 1},
    ]),
    "fortuitousmeet": (cols("FortuitousmeetId ConditionType:string ConditionParameter:string "
                            "ConditionValue:string FortuitousmeetName:string HandBookTips:string"), [
        {"FortuitousmeetId": 1, "ConditionType": "1;12", "ConditionParameter": "meet_npc_1;meet_npc_2",
         "ConditionValue": "1;1", "FortuitousmeetName": "Meet1"},
        {"FortuitousmeetId": 2, "ConditionType": "4", "ConditionParameter": "777", "ConditionValue": "3",
         "FortuitousmeetName": "Meet2", "HandBookTips": "Tips2"},
    ]),
    "item": (cols("ItemId:string ItemName:string"), [{"ItemId": "777", "ItemName": "Item777"}]),
    "discover_controller": (cols("ID TriggerNpc:string Type GuideTitle:string"),
                            [{"ID": 2009001, "TriggerNpc": "ts_trial", "Type": 1, "GuideTitle": "TrialName"}]),
    "discover_controller_level": (cols("SID ControllerId Level Condition:string CPValue:string Star"), [
        {"SID": 3, "ControllerId": 2009001, "Level": 3, "Condition": "52", "CPValue": "3000", "Star": 3},
        {"SID": 1, "ControllerId": 2009001, "Level": 1, "Condition": "50", "CPValue": "1000", "Star": 1},
        {"SID": 2, "ControllerId": 2009001, "Level": 2, "Condition": "51", "CPValue": "2000", "Star": 2},
    ]),
    # The layers' Conditions: a player level (Type 1, "1,<level>"), except 52, a condition of another kind.
    "player_condition": (cols("Id Type Param:string"), [
        {"Id": 50, "Type": 1, "Param": "1,25"}, {"Id": 51, "Type": 1, "Param": "1,27"},
        {"Id": 52, "Type": 7, "Param": "220502"},
    ]),
}
TEXTS = {
    "MapName9": "Test Region", "N101": "Lake Chest One", "D101": "Find the lake chests.",
    "N102": "Guardian Chest", "D102": "Guarded.", "N103": "Tang Sect Chest One", "D103": "Tang.",
    "N110": "Cooperative Chest One", "N111": "Mysterious Frost Coffer I", "N112": "Wolf Thief Tyrant Chest", "D112": "Beat the boss.", "N113": "Odd Chest",
    "N301": "Light Up! Teleport", "Name_tp_1": "North Teleport Point", "Meet1": "Two Friends",
    "Meet2": "Lost Items", "Item777": "Old Coin", "TrialName": "Trial of Strength: Test.", "Tips2": "Someone lost coins.", "BookTitle_90101": "A Book",
}
ZH = {**TEXTS, "D103": "使用钩爪，找到唐门宝箱。"}


def make_game(root, tables=TABLES, zh=ZH):
    config = root / "BuildRes" / "config"
    config.mkdir(parents=True)
    for name, (columns, rows) in tables.items():
        (config / f"{name}.xc").write_bytes(encode_table(columns, rows))
    for name, texts in (("language_english", TEXTS), ("language_portuguese", {k: f"pt {v}" for k, v in TEXTS.items()}),
                        ("language", zh)):
        rows = [{"Id": k, "Zhs": v} for k, v in texts.items()]
        (config / f"{name}.xc").write_bytes(encode_table(cols("Id:string Zhs:string"), rows))
    return GameFiles(root)


def make_project(root, map_id="testmap"):
    (root / "i18n").mkdir(parents=True)
    (root / "i18n" / "en.json").write_text(json.dumps({f"map.{map_id}": "Test Region"}), encoding="utf-8")
    (root / "data").mkdir()
    (root / "data" / "maps.json").write_text(json.dumps({map_id: {"image": {"width": 1000, "height": 1000},
                                                                  "exploration": {"milestones": [10, 20, 30]}}}),
                                             encoding="utf-8")


def read_rows(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------ tests

class TableFormat(unittest.TestCase):
    def test_round_trip_of_every_value_kind(self):
        columns = cols("a b:string c:float d:vector2 e:vector3 f:string g h:int64")
        long_text = "长" * 60  # 180 bytes: the u16-length string tag
        rows = [{"a": 0, "b": "", "c": 1.5, "d": [1.0, -2.0], "e": [0.5, 1.0, 2.0], "f": long_text, "g": 70000,
                 "h": 60000020001},
                {"a": 255, "b": "x", "c": 0.0, "d": [0.0, 0.0], "e": [0.0, 0.0, 0.0], "f": "y", "g": -1,
                 "h": -(2 ** 63)},
                {"a": -1000, "b": "z", "c": 0.0, "d": [0.0, 0.0], "e": [0.0, 0.0, 0.0], "f": "", "g": 2 ** 31 - 1,
                 "h": 2 ** 63 - 1}]
        table = parse_table(encode_table(columns, rows))
        self.assertEqual(table["columns"], ["a", "b", "c", "d", "e", "f", "g", "h"])
        self.assertEqual(table["types"][3], "vector2")
        self.assertEqual(table["rows"], rows)

    def test_integers_are_signed_and_up_to_8_bytes(self):
        # Bytes as the game writes them; the expected values are the ones that make sense in their tables
        # (soulbone_group.SoulBoneYear -1000, monster_aggrotype.LevelDiff -20, the PosId of
        # scene_static_position, whose 6-byte ids start where the 5-byte ones would turn negative).
        cases = {b"\x01\xec": -20, b"\x01\x7f": 127, b"\x02\xfc\x18": -1000, b"\x02\x00\xff": 255,
                 b"\x04\x7f\xff\xff\xff": 2 ** 31 - 1, b"\x04\xff\xff\xff\xff": -1,
                 b"\x09\x02\x54\x0b\xe4\x01": 10000000001, b"\x0a\x00\x80\x15\x34\xe0\x3d": 550111600701,
                 b"\x0b\xff\xff\xff\xff\xff\xff\xfe": -2, b"\x0c\x80" + bytes(7): -(2 ** 63)}
        for raw, expected in cases.items():
            with self.subTest(raw=raw.hex(" ")):
                header = b"".join(encode_value(x) for x in ("desc", "int64", "a"))
                row = (len(raw) + 2).to_bytes(2, "big") + raw
                data = b"LRGB" + struct.pack(">6I", 1, 4, 0, 0, 0, len(row)) + header + row
                self.assertEqual(parse_table(data)["rows"], [{"a": expected}])

    def test_an_empty_table_keeps_its_header(self):
        # The game writes a table with no rows with 0 columns and 0 data size, then its header anyway.
        header = b"".join(encode_value(x) for x in ("desc a", "desc b", "int", "string", "a", "b"))
        data = b"LRGB" + struct.pack(">6I", 0, 3, 0, 0, 0, 0) + header
        table = parse_table(data)
        self.assertEqual(table["columns"], ["a", "b"])
        self.assertEqual(table["types"], ["int", "string"])
        self.assertEqual(table["rows"], [])
        self.assertEqual(parse_table(b"LRGB" + struct.pack(">6I", 0, 3, 0, 0, 0, 0))["rows"], [])
        with self.assertRaisesRegex(FormatError, "empty table"):
            parse_table(data + encode_value("c"))
        with self.assertRaisesRegex(FormatError, "empty table"):
            parse_table(data + b"".join(encode_value(x) for x in ("d", "int", 7)))

    def test_rejects_damaged_files(self):
        good = encode_table(cols("a"), [{"a": 1}])
        with self.assertRaisesRegex(FormatError, "magic"):
            parse_table(b"XXXX" + good[4:])
        with self.assertRaisesRegex(FormatError, "data size"):
            parse_table(good + b"\x00")
        bad_length = bytearray(good)
        bad_length[-3] += 1  # the row's declared length (low byte)
        with self.assertRaisesRegex(FormatError, "declares"):
            parse_table(bytes(bad_length))
        unknown = bytearray(good)
        unknown[-2] = 0x0D  # the value's tag
        with self.assertRaisesRegex(FormatError, "unknown value tag 0x0d"):
            parse_table(bytes(unknown))

    def test_the_newer_copy_of_a_table_wins(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for base, value in (("BuildRes", 1), ("Res", 2)):
                (root / base / "config").mkdir(parents=True)
                (root / base / "config" / "t.xc").write_bytes(encode_table(cols("a"), [{"a": value}]))
            lists = {"BuildRes/internal_file_list.txt": "config/t.xc\t402\t1\tx\t402/config/t.xc\t0\n",
                     "Res/external_file_list.txt": "config/t.xc\t300\t1\tx\t300/config/t.xc\t1\n"}
            for path, text in lists.items():
                (root / path).write_text(text, encoding="utf-8")
            self.assertEqual(GameFiles(root).rows("t"), [{"a": 1}])
            (root / "Res/external_file_list.txt").write_text("config/t.xc\t460\t1\tx\t431/config/t.xc\t1\n",
                                                             encoding="utf-8")
            self.assertEqual(GameFiles(root).rows("t"), [{"a": 2}])


class Helpers(unittest.TestCase):
    def test_slugs_follow_the_existing_entry_ids(self):
        cases = [("Nuoding Academy Chest One", "chest_normal", "nuoding-academy-1"),
                 ("Wind Rest Plains Chest", "chest_normal", "wind-rest-plains"),
                 ("Pillar of Empty Path I", "chest_challenge", "pillar-empty-path-1"),
                 ("Cooperative Chest Two", "chest_coop", "coop-2"),
                 ("Moon Pavilion Cooperative Chest One", "chest_coop", "moon-pavilion-coop-1"),
                 ("Hidden Chest III", "chest_normal", "hidden-3"),
                 ("Andy's Dilemma", "encounter", "andys-dilemma"),
                 ("King of Onlookers", "encounter", "king-of-onlookers"),
                 ("Light Up! Teleport", "teleport", "light-up-teleport"),
                 ("Shrine Crystal", "crystal", "shrine-crystal")]
        for name, kind, want in cases:
            self.assertEqual(game_data.slug(name, kind), want, name)

    def test_site_names_drop_the_closing_period_and_use_a_colon_in_trials(self):
        name = {"en": "Trial of Strength: Choice.", "pt": "Provação da Força · Escolha.", "zh": "力之试炼·抉择"}
        self.assertEqual(game_data.site_name(name, trial=True),
                         {"en": "Trial of Strength: Choice", "pt": "Provação da Força: Escolha", "zh": "力之试炼·抉择"})
        self.assertEqual(game_data.site_name({"en": "Wait...", "pt": "Um · Dois.", "zh": "。"}),
                         {"en": "Wait...", "pt": "Um · Dois", "zh": "。"})

    def test_coordinates_round_half_to_even_like_unity(self):
        self.assertEqual(game_data.game_xy([-411.5, 0, 0.4]), (100, 512))
        self.assertEqual(game_data.game_xy([-410.5, 0, -0.6]), (102, 511))


class Extraction(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.region = game_data.Region(make_game(Path(self.tmp.name)), SCENE)

    def tearDown(self):
        self.tmp.cleanup()

    def items(self, kind):
        return [i for i in self.region.items if i["type"] == kind]

    def test_chests_with_their_entry_position_index_and_tags(self):
        chests = {i["source"]: i for i in self.items("chest_normal")}
        self.assertEqual(set(chests), {"box_a", "box_b", "box_g", "box_orphan", "box_tang"})
        self.assertEqual(chests["box_b"]["points"], [(110, 210)])  # 110.5 rounds to even
        self.assertEqual((chests["box_a"]["index"], chests["box_b"]["index"]), (1, 2))
        self.assertEqual(chests["box_g"]["tags"], {"guarded"})
        self.assertEqual(chests["box_tang"]["tags"], {"grappling_hook"})  # from the Chinese description
        self.assertEqual(chests["box_a"]["tags"], set())
        self.assertFalse(self.region.entries[199]["listed"])

    def test_decryption_chests_by_entry_name(self):
        self.assertEqual([i["source"] for i in self.items("chest_coop")], ["box_coop"])
        self.assertEqual([i["extra"] for i in self.items("chest_contract")], [{"contract": "frost"}])
        self.assertEqual([i["source"] for i in self.items("chest_boss")], ["box_boss"])  # guarded: BoxType 8
        self.assertIn(("decryption chest of a kind the site has no type for", "box_odd in 'Odd Chest'"),
                      self.region.skipped)

    def test_decryption_kind_finds_the_type_anywhere_in_the_name(self):
        self.assertEqual(game_data.decryption_kind("Moon Pavilion Cooperative Chest Two"), ("chest_coop", {}))
        self.assertEqual(game_data.decryption_kind("Odd Chest"), (None, {}))
        self.assertEqual(game_data.decryption_kind("Mist Forest High-Level Chest"), ("chest_puzzle", {}))

    def test_trials_teleports_books_and_encounters(self):
        [trial] = self.items("divine_trial")
        self.assertEqual((trial["points"], trial["extra"]["subtype"], trial["name"]["en"]),
                         ([(600, 600)], "combat", "Trial of Strength: Test"))
        self.assertEqual(trial["stages"], [{"stage": 1, "stars": 1, "cp": 1000, "level": 25},
                                           {"stage": 2, "stars": 2, "cp": 2000, "level": 27},
                                           {"stage": 3, "stars": 3, "cp": 3000, "level": None}])
        [tp] = self.items("teleport")
        self.assertEqual(tp["name"], {"en": "North Teleport Point", "pt": "pt North Teleport Point",
                                      "zh": "North Teleport Point"})
        [book] = self.items("book")
        self.assertEqual((book["points"], book["name"]["en"]), ([(900, 900)], "A Book"))
        [meet] = self.items("encounter")
        self.assertEqual(meet["points"], [(800, 800), (810, 790)])
        self.assertIn(("encounter without a position (its trigger is not an NPC)", "Lost Items: item 777 x3 (Old Coin)"),
                      self.region.skipped)
        self.assertEqual(self.region.entries[702]["desc"]["en"], "Someone lost coins.")  # from HandBookTips

    def test_respawned_chests_by_group(self):
        chests = {i["source"]: i for i in self.items("chest_respawn")}
        self.assertEqual(set(chests), {"nd_Newactivitybox_normal_A_01", "nd_Newactivitybox_normal_A_02",
                                       "nd_Newactivitybox_good_B_01"})  # this scene only, known groups only
        a1 = chests["nd_Newactivitybox_normal_A_01"]
        self.assertEqual((a1["note"], a1["index"], a1["points"], a1["tags"]),
                         ("respawn-normal-a", 1, [(100, 200)], {"purple_demon_eye"}))
        self.assertEqual(chests["nd_Newactivitybox_normal_A_02"]["index"], 2)
        entry = self.region.entries["respawn-normal-a"]
        self.assertEqual((entry["kind"], entry["listed"], entry["count"]), ("chest_respawn", False, 2))
        self.assertIn(("respawned chest outside the known groups", "nd_Newactivitybox_rare_A_01"), self.region.skipped)

    def test_a_game_without_respawned_chests(self):
        tables = {k: v for k, v in TABLES.items() if k not in ("activity_explore_value", "magic_pupil_npc")}
        with tempfile.TemporaryDirectory() as tmp:
            region = game_data.Region(make_game(Path(tmp), tables), SCENE)
        self.assertFalse([i for i in region.items if i["type"] == "chest_respawn"])

    def test_region_values_and_calibration(self):
        self.assertEqual((self.region.value_cap, self.region.milestones), (300, [10, 20, 30]))
        # 0.25 x 4096 = 1024 game units across the image; centre at (512 + 23/2.3, 512 - 46/2.3) = (522, 492).
        cal = game_data.calibration_for(self.region, 1024)
        self.assertAlmostEqual(cal["scaleX"], 1.0)
        self.assertAlmostEqual(cal["offsetX"], 512 - 522)
        self.assertAlmostEqual(cal["scaleY"], -1.0)
        self.assertAlmostEqual(cal["offsetY"], 512 + 492)


class CommandLine(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "project"
        self.game = Path(self.tmp.name) / "game"
        make_project(self.root)
        make_game(self.game)
        self.src = self.root / "data" / "src" / "testmap"

    def tearDown(self):
        self.tmp.cleanup()

    def run_tool(self, *args):
        p = subprocess.run([sys.executable, str(TOOL), *args, "testmap", "--game", str(self.game),
                            "--root", str(self.root)], capture_output=True, text=True, encoding="utf-8")
        return p.returncode, p.stdout + p.stderr

    def test_export_writes_the_csvs_and_lists_what_is_missing(self):
        code, out = self.run_tool("export")
        self.assertEqual(code, 0, out)
        entries = read_rows(self.src / "entries.csv")
        # Chest entries in the game's order (Order), the unlisted one left out; then decryption, teleports...
        self.assertEqual([e["id"] for e in entries],
                         ["guardian", "lake-1", "tang-sect-1", "unlisted-1", "coop-1", "mysterious-frost-coffer-1",
                          "wolf-thief-tyrant", "two-friends", "light-up-teleport", "respawn-normal-a",
                          "respawn-good-b"])
        respawn = entries[-1]
        self.assertEqual((respawn["type"], respawn["name_en"], respawn["name_pt"], respawn["size"], respawn["tags"]),
                         ("chest_respawn", "Respawned Fine Chests B", "Baús Refinados Reaparecidos B", "1",
                          "purple_demon_eye"))
        self.assertIn("Purple Demon Eye", respawn["desc_en"])
        unlisted = entries[3]
        self.assertEqual((unlisted["name_en"], unlisted["size"], unlisted["tags"]),
                         ("Outside the game's list", "1", "unlisted"))
        self.assertEqual((entries[6]["type"], entries[6]["desc_en"]), ("chest_boss", "Beat the boss."))
        self.assertEqual(entries[0]["tags"], "guarded")
        self.assertEqual(entries[1]["name_pt"], "pt Lake Chest One")
        markers = read_rows(self.src / "markers.csv")
        self.assertEqual([(m["id"], m["type"], m["entry"], m["entry_index"], m["x"], m["y"]) for m in markers[:3]],
                         [("testmap-0001", "chest_normal", "guardian", "1", "300", "300"),
                          ("testmap-0002", "chest_normal", "lake-1", "1", "100", "200"),
                          ("testmap-0003", "chest_normal", "lake-1", "2", "110", "210")])
        self.assertEqual([(m["id"], m["entry"], m["entry_index"], m["x"], m["tags"]) for m in markers[-3:]],
                         [("testmap-0013", "respawn-normal-a", "1", "100", ""),
                          ("testmap-0014", "respawn-normal-a", "2", "150", ""),
                          ("testmap-0015", "respawn-good-b", "1", "250", "")])
        meet = [m for m in markers if m["type"] == "encounter"]
        self.assertEqual([(m["id"], m["x"]) for m in meet], [("testmap-0010", "800"), ("testmap-0010", "810")])
        self.assertEqual([(s["stage"], s["level"], s["cp"]) for s in read_rows(self.src / "stages.csv")],
                         [("1", "25", "1000"), ("2", "27", "2000"), ("3", "", "3000")])
        texts = read_rows(self.src / "marker_texts.csv")
        self.assertEqual({t["marker"]: t["en"] for t in texts},
                         {"testmap-0009": "Trial of Strength: Test", "testmap-0011": "North Teleport Point",
                          "testmap-0012": "A Book"})
        self.assertIn("to fill in: unlisted-1: an entry the game does not list (NoteId 199, 1 chest_normal)", out)
        self.assertIn("to fill in: testmap-0006: players", out)
        self.assertIn("to fill in: testmap-0009: level of 1 of its 3 stages", out)

    def test_entries_the_game_lists_without_a_name(self):
        # The teleport entry takes its one teleport's name, as the game's list shows it. The guardian chest has
        # no named object to take one from: an id to rename and a name to fill in.
        notes_cols, notes = TABLES["scene_explore_note"]
        notes = [{**n, "NoteName": ""} if n["Id"] in (102, 301) else n for n in notes]
        game = Path(self.tmp.name) / "game2"
        make_game(game, {**TABLES, "scene_explore_note": (notes_cols, notes)})
        self.game = game
        code, out = self.run_tool("export")
        self.assertEqual(code, 0, out)
        entries = {e["type"] if e["type"] == "teleport" else e["id"]: e for e in read_rows(self.src / "entries.csv")}
        self.assertEqual((entries["teleport"]["id"], entries["teleport"]["name_en"], entries["teleport"]["name_pt"]),
                         ("north-teleport-point", "North Teleport Point", "pt North Teleport Point"))
        self.assertEqual(entries["note-102"]["name_en"], "")
        self.assertIn("to fill in: note-102: the game gives this chest_normal entry (NoteId 102) no name", out)
        self.assertNotIn("note-301", out)
        # Once the owner names it, compare does not report the name the game lacks.
        rows = [{**e, "name_en": "Guardian Chest"} if e["id"] == "note-102" else e for e in entries.values()]
        game_data.write_csv(self.src / "entries.csv", game_data.ENTRY_HEADER, rows)
        code, out = self.run_tool("compare")
        self.assertEqual(code, 0, out)
        self.assertNotIn("in entry 'Guardian Chest' in the CSV", out)
        self.assertNotIn("North Teleport Point", out)

    def test_puzzle_chests_and_seeds(self):
        # The Mixed Area's High-Level Chests are decryption chests of a type of their own, with no entry_index;
        # its seeds are exported with their position and entry_index, and their number is left to the owner.
        explore_cols, explore = TABLES["scene_explore"]
        notes_cols, notes = TABLES["scene_explore_note"]
        npcs_cols, npcs = TABLES["scene_static_npc"]
        tables = {**TABLES,
                  "scene_explore": (explore_cols, explore + [
                      {"Id": 20, "SceneId": SCENE, "Type": 1, "ShowType": 2, "NpcId": "box_hl", "NoteId": 114},
                      {"Id": 21, "SceneId": SCENE, "Type": 8, "ShowType": 6, "NpcId": "seed_2", "NoteId": 801},
                      {"Id": 22, "SceneId": SCENE, "Type": 8, "ShowType": 6, "NpcId": "seed_1", "NoteId": 801}]),
                  "scene_explore_note": (notes_cols, notes + [{"Id": 114, "Order": 6, "NoteName": "N114"},
                                                              {"Id": 801, "Order": 10, "NoteName": "N801"}]),
                  "scene_static_npc": (npcs_cols, npcs + [npc("box_hl", 550, 550), npc("seed_1", 560, 560, "ShowNpc"),
                                                          npc("seed_2", 570, 570, "ShowNpc")])}
        game = Path(self.tmp.name) / "game5"
        make_game(game, tables)
        texts = {"N114": "Bridge High-Level Chest", "N801": "Seeds"}
        for name, lang in (("language_english", "en"), ("language_portuguese", "pt"), ("language", "zh")):
            columns, rows = cols("Id:string Zhs:string"), [{"Id": k, "Zhs": v} for k, v in {**TEXTS, **texts}.items()]
            (game / "BuildRes" / "config" / f"{name}.xc").write_bytes(encode_table(columns, rows))
        self.game = game
        code, out = self.run_tool("export")
        self.assertEqual(code, 0, out)
        markers = read_rows(self.src / "markers.csv")
        [puzzle] = [m for m in markers if m["type"] == "chest_puzzle"]
        self.assertEqual((puzzle["entry"], puzzle["entry_index"], puzzle["x"]), ("bridge-high-level", "", "550"))
        seeds = [m for m in markers if m["type"] == "seed"]
        self.assertEqual([(m["entry"], m["entry_index"], m["x"], m["seed"]) for m in seeds],
                         [("seeds", "1", "570", ""), ("seeds", "2", "560", "")])
        for m in seeds:
            self.assertIn(f"to fill in: {m['id']}: seed, the number the game shows on pickup", out)
        self.assertNotIn("seeds are not exported", out)

    def test_milestones_above_the_value_cap_are_flagged(self):
        code, out = self.run_tool("export")
        self.assertNotIn("above the exploration value cap", out)  # 10, 20, 30 under a cap of 300
        reward_cols, rewards = TABLES["scene_explore_reward"]
        rewards = [{**r, "ExploreValue": 400} if r["Id"] == 3 else r for r in rewards]
        game = Path(self.tmp.name) / "game3"
        make_game(game, {**TABLES, "scene_explore_reward": (reward_cols, rewards)})
        self.game = game
        warning = "milestone 400 is above the exploration value cap 300"
        for command in ("compare", "export"):
            if command == "export":
                shutil.rmtree(self.src)
            code, out = self.run_tool(command)
            self.assertEqual(code, 0, out)
            self.assertIn(warning, out)

    def test_killing_intent_chests_are_not_guarded(self):
        # City of Slaughter: BoxType 8 chests in an entry about 杀意 are sealed by Killing Intent, not guarded.
        game = Path(self.tmp.name) / "game5"
        make_game(game, zh={**ZH, "D102": "找到在杀戮之都内所有杀意守护的宝箱。"})
        self.game = game
        region = game_data.Region(GameFiles(game), SCENE)
        chests = {i["source"]: i for i in region.items if i["type"] == "chest_normal"}
        self.assertEqual(chests["box_g"]["tags"], {"killing_intent"})
        code, out = self.run_tool("export")
        self.assertEqual(code, 0, out)
        entries = {e["id"]: e["tags"] for e in read_rows(self.src / "entries.csv")}
        self.assertEqual(entries["guardian"], "killing_intent")
        self.assertNotIn("testmap-0001: the game says", self.run_tool("compare")[1])

    def test_tags_from_the_chinese_descriptions(self):
        # 遮蔽 is hidden; 隐形 (invisible, "hidden" in the game's English) is purple_demon_eye only; an entry that
        # names both the Grappling Hook and the Xuanyu Hand leaves a chest with no seal to the owner.
        zh = {**ZH, "D101": "找到所有散落的遮蔽宝箱。", "D103": "使用紫极魔瞳，找到地图内所有散落的隐形唐门宝箱。",
              "D102": "使用钩爪和玄玉手，找到地图内剩余的其他唐门宝箱。"}
        game = Path(self.tmp.name) / "game4"
        make_game(game, zh=zh)
        self.game = game
        region = game_data.Region(GameFiles(game), SCENE)
        tags = {i["source"]: (i["tags"], bool(i.get("hook_unconfirmed"))) for i in region.items}
        self.assertEqual(tags["box_a"], ({"hidden"}, False))
        self.assertEqual(tags["box_tang"], ({"purple_demon_eye"}, False))
        self.assertEqual(tags["box_g"], ({"guarded"}, True))
        code, out = self.run_tool("export")
        self.assertEqual(code, 0, out)
        entries = {e["id"]: e["tags"] for e in read_rows(self.src / "entries.csv")}
        self.assertEqual((entries["lake-1"], entries["tang-sect-1"], entries["guardian"]),
                         ("hidden", "purple_demon_eye", "guarded"))
        self.assertIn("to fill in: testmap-0001: tag grappling_hook, once checked in-game (its entry mixes", out)
        mixed = "testmap-0001: its entry mixes Grappling Hook and Xuanyu Hand chests"
        self.assertIn(mixed, self.run_tool("compare")[1])
        markers = read_rows(self.src / "markers.csv")
        by_id = {m["id"]: m for m in markers}
        by_id["testmap-0001"]["tags"] = "grappling_hook"
        tang = next(m for m in markers if m["entry"] == "tang-sect-1")
        tang["tags"] = "hidden"
        game_data.write_csv(self.src / "markers.csv", game_data.MARKER_HEADER, markers)
        code, out = self.run_tool("compare")
        self.assertNotIn(mixed, out)
        self.assertIn(f"{tang['id']}: 'hidden' in the CSV, the game does not say so", out)
        # An alternative names the skill too (SPEC 4.3): 'grappling_hook|double_jump' is a Grappling Hook chest.
        by_id["testmap-0001"]["tags"] = "grappling_hook|double_jump"
        game_data.write_csv(self.src / "markers.csv", game_data.MARKER_HEADER, markers)
        self.assertNotIn(mixed, self.run_tool("compare")[1])
        self.assertNotIn("the game says 'hidden'", out)

    def test_players_from_the_pads_around_a_coop_chest(self):
        def players(distances, area=40.0):
            npc_cols, npcs = TABLES["scene_static_npc"]
            pads = [npc(f"pad_{n}", 500 + d, 500, "RandomNpc") for n, d in enumerate(distances)]
            # None of these counts: a mechanism that is no pad, a pad for stones, and a pad of another region.
            others = [npc("pillar", 501, 500, "RandomNpc"), npc("stone_pad", 501, 500, "RandomNpc"),
                      npc("far_pad", 501, 500, "RandomNpc", scene=5)]
            op_cols, _ = TABLES["operation_npc"]
            ops = [{"Id": f"pad_{n}", "Type": 1, "ActivateCondParams": "1:player"} for n in range(len(distances))]
            ops += [{"Id": "pillar", "Type": 0}, {"Id": "stone_pad", "Type": 1, "ActivateCondParams": "2:stone_1"},
                    {"Id": "far_pad", "Type": 1, "ActivateCondParams": "1:player"}]
            area_cols, _ = TABLES["operationunlock_box_npc"]
            self.game = Path(self.tmp.name) / f"pads{len(list(Path(self.tmp.name).iterdir()))}"
            # A pad may have several identical rows (City of Slaughter's do): it still counts once.
            make_game(self.game, {**TABLES, "scene_static_npc": (npc_cols, npcs + pads + pads + others),
                                  "operation_npc": (op_cols, ops),
                                  "operationunlock_box_npc": (area_cols, [{"Id": "box_coop", "SearchArea": area}])})
            region = game_data.Region(GameFiles(self.game), SCENE)
            return next(i for i in region.items if i["source"] == "box_coop")["extra"]["players"]

        self.assertIsNone(players([]))
        self.assertEqual(players([1.5]), "1")           # the chest is within reach from the pad
        self.assertEqual(players([14.0, 20.0], 15.0), "2")  # the second pad is out of the search area
        self.assertEqual(players([5.0, 10.0, 31.0]), "4")
        code, out = self.run_tool("export")
        self.assertEqual(code, 0, out)
        self.assertNotIn(": players", out)
        markers = read_rows(self.src / "markers.csv")
        [coop] = [m for m in markers if m["type"] == "chest_coop"]
        self.assertEqual(coop["players"], "4")
        coop["players"] = "3"
        game_data.write_csv(self.src / "markers.csv", game_data.MARKER_HEADER, markers)
        self.assertIn(f"{coop['id']}: players '3' in the CSV, '4' in the game", self.run_tool("compare")[1])

    def test_a_chest_revealed_by_a_fog_lamp_is_not_hidden(self):
        # The Mixed Area's Mist Chests are ShowNpc, like the hidden ones, but Lizard Skeleton Fire reveals them.
        npc_cols, npcs = TABLES["scene_static_npc"]
        npcs = [{**n, "Script": "ShowNpc"} if n["NpcID"] in ("box_a", "box_g") else n for n in npcs]
        game = Path(self.tmp.name) / "lamps"
        make_game(game, {**TABLES, "scene_static_npc": (npc_cols, npcs)},
                  zh={**ZH, "D101": "使用蜥骸之火点亮雾灯，找到地图内所有的初级迷雾宝箱。"})
        region = game_data.Region(GameFiles(game), SCENE)
        tags = {i["source"]: i["tags"] for i in region.items}
        self.assertEqual(tags["box_a"], {"lizard_skeleton_fire"})
        self.assertEqual(tags["box_g"], {"guarded", "hidden"})

    def test_seals_from_the_xuanyu_hand_table(self):
        def chests(effects, d101="使用玄玉手，找到地图内所有散落的元素唐门宝箱。"):
            seal_cols, _ = TABLES["xuanyuhand_npc"]
            game = Path(self.tmp.name) / f"seals{len(list(Path(self.tmp.name).iterdir()))}"
            make_game(game, {**TABLES, "xuanyuhand_npc": (seal_cols, [
                {"Id": k, "Level": 1, "EffectId": v, "EffectDisapperId": 1} for k, v in effects.items()])},
                zh={**ZH, "D101": d101})
            self.game = game
            region = game_data.Region(GameFiles(game), SCENE)
            return {i["source"]: i for i in region.items if i["type"] == "chest_normal"}

        found = chests({"box_a": 90223, "box_b": 90226, "box_tang": 90228})
        self.assertEqual([found[k]["tags"] & game_data.FULL_TAGS for k in ("box_a", "box_b", "box_tang")],
                         [{"poison_seal"}, {"fire_seal"}, {"frost_seal"}])
        code, out = self.run_tool("export")
        self.assertEqual(code, 0, out)
        self.assertNotIn("seal", out)  # nothing left to fill in
        markers = read_rows(self.src / "markers.csv")
        lake = [m for m in markers if m["entry"] == "lake-1"]
        self.assertEqual([m["tags"] for m in lake], ["poison_seal", "fire_seal"])
        self.assertIn("Marker differences: 0", self.run_tool("compare")[1])
        # A wrong seal is reported both ways, and so is a missing one.
        lake[0]["tags"], lake[1]["tags"] = "frost_seal", ""
        game_data.write_csv(self.src / "markers.csv", game_data.MARKER_HEADER, markers)
        out = self.run_tool("compare")[1]
        self.assertIn(f"{lake[0]['id']}: the game says 'poison_seal', the CSV does not", out)
        self.assertIn(f"{lake[0]['id']}: 'frost_seal' in the CSV, the game does not say so", out)
        self.assertIn(f"{lake[1]['id']}: the game says 'fire_seal', the CSV does not", out)
        # A chest of a Xuanyu Hand entry with no seal in the game (Tian Dou has one), and a seal not seen yet.
        found = chests({"box_a": 12345})
        self.assertFalse(found["box_a"]["tags"] & game_data.FULL_TAGS)
        shutil.rmtree(self.src)
        out = self.run_tool("export")[1]
        self.assertIn("left out, Xuanyu Hand seal of a kind the site has no tag for: box_a (EffectId 12345)", out)
        self.assertIn(f"to fill in: {lake[1]['id']}: nothing, if the chest has no seal in-game", out)
        self.assertNotIn(f"to fill in: {lake[0]['id']}", out)
        # An entry that mixes both skills: a sealed chest needs no question, the other one does.
        found = chests({"box_a": 90226}, "使用钩爪和玄玉手，找到地图内剩余的其他唐门宝箱。")
        self.assertEqual([(found[k]["tags"], found[k]["hook_unconfirmed"]) for k in ("box_a", "box_b")],
                         [({"fire_seal"}, False), (set(), True)])

    def test_export_never_overwrites_a_map_with_markers(self):
        self.src.mkdir(parents=True)
        (self.src / "markers.csv").write_text("id,type,x,y\ntestmap-0001,book,1,1\n", encoding="utf-8")
        code, out = self.run_tool("export")
        self.assertNotEqual(code, 0)
        self.assertIn("already has rows", out)
        self.assertEqual(len(read_rows(self.src / "markers.csv")), 1)

    def test_compare_reports_each_kind_of_difference(self):
        self.assertEqual(self.run_tool("export")[0], 0)
        markers = read_rows(self.src / "markers.csv")
        by_id = {m["id"]: m for m in markers}
        by_id["testmap-0002"]["x"] = "101"           # off by 1: counted, not listed
        by_id["testmap-0003"]["x"] = "112"           # off by 2: listed
        by_id["testmap-0003"]["entry_index"] = "3"
        markers = [m for m in markers if m["id"] != "testmap-0012"]  # the book goes missing
        markers.append({**by_id["testmap-0001"], "id": "testmap-0099", "x": "50", "y": "50"})  # not in the game
        game_data.write_csv(self.src / "markers.csv", game_data.MARKER_HEADER, markers)
        entries = read_rows(self.src / "entries.csv")
        entries[1]["size"] = "3"
        entries[1]["desc_en"] = "Old text."
        entries[0]["tags"] = ""
        game_data.write_csv(self.src / "entries.csv", game_data.ENTRY_HEADER, entries)
        # An encounter with no position, added by hand: compared by its name.
        meet = next(e for e in entries if e["type"] == "encounter")
        entries.append({**meet, "id": "lost-items", "name_en": "Lost Items", "name_pt": "pt Lost Items",
                        "name_zh": "Lost Items", "desc_en": "Coins.",
                        "desc_pt": "", "desc_zh": ""})
        game_data.write_csv(self.src / "entries.csv", game_data.ENTRY_HEADER, entries)
        stages = read_rows(self.src / "stages.csv")
        stages[1]["stars"] = "5"
        stages[0]["level"] = "26"
        stages[1]["level"] = ""
        stages[2]["level"] = "40"  # the game has no level for this layer: not compared
        game_data.write_csv(self.src / "stages.csv", ["trial", "stage", "stars", "level", "cp"], stages)
        code, out = self.run_tool("compare")
        self.assertEqual(code, 0, out)
        for line in ["1 off by 1",
                     "off by 2: testmap-0003 chest_normal (112, 210) vs game [(110, 210)]",
                     "book npc_book_90101 at (900, 900)",
                     "testmap-0099 chest_normal (50, 50)",
                     "testmap-0003: entry_index 3 in the CSV, 2 in the game",
                     "testmap-0001: the game says 'guarded', the CSV does not",
                     "lake-1: size 3 in the CSV, 2 in the game",
                     "lake-1: desc_en 'Old text.' in the CSV, 'Find the lake chests.' in the game",
                     "testmap-0009 stage 2: 5 stars in the CSV, 2 in the game",
                     "testmap-0009 stage 1: level 26 in the CSV, 25 in the game",
                     "testmap-0009 stage 2: level empty in the CSV, 27 in the game",
                     "lost-items: desc_en 'Coins.' in the CSV, 'Someone lost coins.' in the game",
                     "lost-items: desc_pt empty in the CSV, the game has 'pt Someone lost coins.'",
                     "calibration in maps.json"]:
            self.assertIn(line, out)
        self.assertNotIn("milestones in maps.json", out)
        self.assertNotIn("Trial of Strength: Test.", out)
        self.assertNotIn("stage 3: level", out)
        self.assertNotIn("unlisted-1", out)  # the site's own entry: matched by position, names not compared
        self.assertNotIn("respawn-", out)  # the respawned chest at box_a's place is not taken for box_a
        self.assertNotIn("different order", out)  # the site's wording is not a difference

    def test_compare_accepts_the_official_calibration(self):
        self.assertEqual(self.run_tool("export")[0], 0)
        maps_path = self.root / "data" / "maps.json"
        maps = json.loads(maps_path.read_text(encoding="utf-8"))
        # 1000 px wide: scale 1000/1024; centre (522, 492) at 500 px.
        k = 1000 / 1024
        maps["testmap"]["calibration"] = {"scaleX": k, "offsetX": 500 - k * 522, "scaleY": -k, "offsetY": 500 + k * 492}
        maps_path.write_text(json.dumps(maps), encoding="utf-8")
        code, out = self.run_tool("compare")
        self.assertEqual(code, 0, out)
        self.assertNotIn("calibration in maps.json", out)


if __name__ == "__main__":
    unittest.main()
