import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class LayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "layout" / "layout.json").read_text(encoding="utf-8"))
        cls.keys = {item["label"]: item for item in cls.data["keys"]}

    def test_requested_phonetic_keys(self):
        expected = {
            "a": "ع", "ğ": "غ", "g": "گ", "k": "ك", "s": "س",
            "ş": "ش", "v": "و", "c": "ج", "ç": "چ", "x": "خ",
            "n": "ن", "q": "ڭ", "e": "ا",
        }
        self.assertEqual({key: self.keys[key]["base"] for key in expected}, expected)

    def test_related_letters_are_on_modifier_layers(self):
        self.assertEqual(self.keys["w"]["base"], "ء")
        self.assertEqual(self.keys["w"]["shift"], "ؤ")
        self.assertEqual(self.keys["w"]["altgr"], "ئ")
        self.assertNotIn("shift_altgr", self.keys["w"])
        self.assertEqual(self.keys["s"]["shift"], "ث")
        self.assertEqual(self.keys["s"]["altgr"], "ص")
        self.assertEqual(self.keys["z"]["shift"], "ذ")
        self.assertEqual(self.keys["z"]["altgr"], "ظ")
        self.assertEqual(self.keys["k"]["shift"], "ق")
        self.assertEqual(self.keys["h"]["shift"], "ح")
        self.assertEqual(self.keys["e"]["shift"], "آ")
        self.assertEqual(self.keys["n"]["shift"], "ڭ")

    def test_duplicate_vowel_keys_expose_related_forms(self):
        self.assertEqual(self.keys["u"]["shift"], "ؤ")
        self.assertEqual(self.keys["v"]["shift"], "ؤ")
        self.assertEqual(self.keys["ı"]["shift"], "ى")
        self.assertEqual(self.keys["i"]["shift"], "ئ")

    def test_ottoman_unicode_choices(self):
        self.assertEqual(ord(self.keys["k"]["base"]), 0x0643)  # Arabic kaf
        self.assertEqual(ord(self.keys["y"]["base"]), 0x06CC)  # Farsi yeh
        self.assertEqual(ord(self.keys["q"]["base"]), 0x06AD)  # NG / sağır kef

    def test_core_alphabet_is_covered(self):
        outputs = {item.get(layer) for item in self.data["keys"] for layer in ("base", "shift", "altgr", "shift_altgr")}
        required = set("ابتثجچحخدذرزژسشصضطظعغفقكگلمنهویپڭء")
        self.assertFalse(required - outputs, f"Missing letters: {required - outputs}")

    def test_windows_source_encoding_and_line_endings(self):
        raw = (ROOT / "windows" / "osmanlica_q.klc").read_bytes()
        self.assertTrue(raw.startswith(b"\xff\xfe"))
        text = raw[2:].decode("utf-16-le")
        self.assertIn("\r\n", text)
        self.assertNotIn("\n", text.replace("\r\n", ""))


if __name__ == "__main__":
    unittest.main()
