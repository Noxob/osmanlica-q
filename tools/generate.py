#!/usr/bin/env python3
"""Generate Windows KLC, Keyman and documentation from layout/layout.json."""

from __future__ import annotations

import codecs
import json
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LAYOUT_PATH = ROOT / "layout" / "layout.json"

POSITIONS = {
    "K_Q": ("10", "Q"), "K_W": ("11", "W"), "K_E": ("12", "E"),
    "K_R": ("13", "R"), "K_T": ("14", "T"), "K_Y": ("15", "Y"),
    "K_U": ("16", "U"), "K_I": ("17", "I"), "K_O": ("18", "O"),
    "K_P": ("19", "P"), "K_LBRKT": ("1a", "OEM_4"),
    "K_RBRKT": ("1b", "OEM_6"),
    "K_A": ("1e", "A"), "K_S": ("1f", "S"), "K_D": ("20", "D"),
    "K_F": ("21", "F"), "K_G": ("22", "G"), "K_H": ("23", "H"),
    "K_J": ("24", "J"), "K_K": ("25", "K"), "K_L": ("26", "L"),
    "K_COLON": ("27", "OEM_1"), "K_QUOTE": ("28", "OEM_7"),
    "K_Z": ("2c", "Z"), "K_X": ("2d", "X"), "K_C": ("2e", "C"),
    "K_V": ("2f", "V"), "K_B": ("30", "B"), "K_N": ("31", "N"),
    "K_M": ("32", "M"), "K_COMMA": ("33", "OEM_COMMA"),
    "K_PERIOD": ("34", "OEM_PERIOD"),
}

NUMBER_KEYS = [
    ("02", "1", "1", "!"), ("03", "2", "2", "'"),
    ("04", "3", "3", "^"), ("05", "4", "4", "+"),
    ("06", "5", "5", "%"), ("07", "6", "6", "&"),
    ("08", "7", "7", "/"), ("09", "8", "8", "("),
    ("0a", "9", "9", ")"), ("0b", "0", "0", "="),
]

PUNCTUATION = [
    ("0c", "OEM_MINUS", "*", "?"),
    ("0d", "OEM_PLUS", "-", "_"),
    ("29", "OEM_3", '"', "'"),
    ("2b", "OEM_5", ",", ";"),
    ("35", "OEM_2", ".", ":"),
    ("56", "OEM_102", "<", ">"),
]


def cp(value: str | None) -> str:
    if not value:
        return "-1"
    if len(value) != 1:
        raise ValueError(f"KLC cells must contain exactly one character: {value!r}")
    return f"{ord(value):04x}"


def uname(value: str | None) -> str:
    if not value:
        return "<none>"
    return unicodedata.name(value, f"U+{ord(value):04X}")


def generate_klc(data: dict) -> None:
    marks = {x["digit"]: x["mark"] for x in data["diacritics"]}
    arabic_digits = {str(n): chr(0x0660 + n) for n in range(10)}
    lines = [
        "// Generated from layout/layout.json; do not edit by hand.",
        "// UTF-16 Unicode output; source file intentionally uses CRLF.",
        'KBD\tOSMQFON\t"Osmanlica Q - Fonetik"', "",
        'COPYRIGHT\t"Copyright (c) 2026 Osmanlica Q contributors"',
        'COMPANY\t"Osmanlica Q contributors"',
        'LOCALENAME\t"tr-TR"', 'LOCALEID\t"0000041f"',
        'VERSION\t0.1', "", "SHIFTSTATE", "", "0", "1", "2", "6", "7", "",
        "LAYOUT", "", "//SC\tVK_\t\tCap\t0\t1\t2\t6\t7", "",
    ]
    for sc, vk, base, shift in NUMBER_KEYS:
        lines.append(
            f"{sc}\t{vk}\t\t0\t{cp(base)}\t{cp(shift)}\t-1\t{cp(marks[base])}\t{cp(arabic_digits[base])}"
            f"\t// {uname(base)}, {uname(shift)}, {uname(marks[base])}, {uname(arabic_digits[base])}"
        )
    for sc, vk, base, shift in PUNCTUATION[:2]:
        lines.append(f"{sc}\t{vk}\t0\t{cp(base)}\t{cp(shift)}\t-1\t-1\t-1")
    by_id = {key["id"]: key for key in data["keys"]}
    for key_id, (sc, vk) in POSITIONS.items():
        key = by_id[key_id]
        values = [key.get(name) for name in ("base", "shift", "altgr", "shift_altgr")]
        comment = ", ".join(uname(value) for value in values)
        lines.append(
            f"{sc}\t{vk}\t\t0\t{cp(values[0])}\t{cp(values[1])}\t-1\t{cp(values[2])}\t{cp(values[3])}\t// {comment}"
        )
    for sc, vk, base, shift in PUNCTUATION[2:]:
        lines.append(f"{sc}\t{vk}\t0\t{cp(base)}\t{cp(shift)}\t-1\t-1\t-1")
    lines.extend([
        "39\tSPACE\t\t0\t0020\t0020\t-1\t00a0\t00a0", "",
        "KEYNAME", "", "01\tEsc", "0e\tBackspace", "0f\tTab", "1c\tEnter",
        "1d\tCtrl", "2a\tShift", '36\t"Right Shift"', "38\tAlt", "39\tSpace",
        '3a\t"Caps Lock"', "", "KEYNAME_EXT", "", '1d\t"Right Ctrl"',
        '38\t"Right Alt"', '5b\t"Left Windows"', '5c\t"Right Windows"',
        "5d\tApplication", "", "DESCRIPTIONS", "", "0409\tOsmanlica Q - Fonetik",
        "041f\tOsmanlica Q - Fonetik", "", "LANGUAGENAMES", "",
        "0409\tTurkish (Turkey)", "041f\tTurkish (Turkey)", "", "ENDKBD", "",
    ])
    path = ROOT / "windows" / "osmanlica_q.klc"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(codecs.BOM_UTF16_LE + "\r\n".join(lines).encode("utf-16-le"))


def rule(modifier: str, key_id: str, value: str) -> str:
    prefix = f"{modifier} " if modifier else ""
    return f"+ [{prefix}{key_id}] > U+{ord(value):04X}"


def generate_keyman(data: dict) -> None:
    lines = [
        "c Generated from layout/layout.json; do not edit by hand.",
        "store(&VERSION) '15.0'",
        "store(&NAME) 'Osmanlıca Q – Fonetik'",
        "store(&COPYRIGHT) 'MIT License, 2026 Osmanlıca Q contributors'",
        "store(&MESSAGE) 'Türkçe Q kas hafızasını koruyan fonetik Osmanlı Türkçesi klavyesi.'",
        "store(&TARGETS) 'any'",
        "store(&LAYOUTFILE) 'osmanlica_q.keyman-touch-layout'",
        f"store(&KEYBOARDVERSION) '{data['version']}'",
        "", "begin Unicode > use(main)", "", "group(main) using keys", "",
    ]
    for key in data["keys"]:
        lines.append(rule("", key["id"], key["base"]))
        lines.append(rule("SHIFT", key["id"], key.get("shift", key["base"])))
        if key.get("altgr"):
            lines.append(rule("RALT", key["id"], key["altgr"]))
        if key.get("shift_altgr"):
            lines.append(rule("SHIFT RALT", key["id"], key["shift_altgr"]))
    for item in data["diacritics"]:
        lines.append(rule("RALT", f"K_{item['digit']}", item["mark"]))
        lines.append(rule("SHIFT RALT", f"K_{item['digit']}", chr(0x0660 + int(item["digit"]))))
    lines.append("")
    path = ROOT / "keyman" / "source" / "osmanlica_q.kmn"
    path.parent.mkdir(parents=True, exist_ok=True)
    with codecs.open(path, "w", "utf-8-sig") as handle:
        handle.write("\n".join(lines))


def touch_key(key: dict) -> dict:
    result = {"id": key["id"], "text": key["base"], "hint": key["label"]}
    alternates = []
    seen = {key["base"]}
    for field in ("shift", "altgr", "shift_altgr"):
        value = key.get(field)
        if value and value not in seen:
            alternates.append({"id": f"U_{ord(value):04X}", "text": value})
            seen.add(value)
    if alternates:
        result["sk"] = alternates
    return result


def generate_touch_layout(data: dict) -> None:
    by_id = {key["id"]: key for key in data["keys"]}
    rows = [
        ["K_Q", "K_W", "K_E", "K_R", "K_T", "K_Y", "K_U", "K_I", "K_O", "K_P", "K_LBRKT", "K_RBRKT"],
        ["K_A", "K_S", "K_D", "K_F", "K_G", "K_H", "K_J", "K_K", "K_L", "K_COLON", "K_QUOTE"],
        ["K_Z", "K_X", "K_C", "K_V", "K_B", "K_N", "K_M", "K_COMMA", "K_PERIOD"],
    ]
    default_rows = [{"id": i + 1, "key": [touch_key(by_id[x]) for x in row]} for i, row in enumerate(rows)]
    default_rows[2]["key"].append({"id": "K_BKSP", "text": "*BkSp*", "width": 120, "sp": 1})
    default_rows.append({"id": 4, "key": [
        {"id": "K_NUMERALS", "text": "123", "width": 140, "sp": 1, "nextlayer": "numeric"},
        {"id": "K_LOPT", "text": "*Menu*", "width": 120, "sp": 1},
        {"id": "K_SPACE", "text": "", "width": 520},
        {"id": "U_061F", "text": "؟"},
        {"id": "K_ENTER", "text": "*Enter*", "width": 140, "sp": 1},
    ]})
    digit_keys = []
    for item in data["diacritics"]:
        digit = item["digit"]
        digit_keys.append({
            "id": f"U_{ord(digit):04X}", "text": digit,
            "sk": [
                {"id": f"U_{ord(item['mark']):04X}", "text": item["mark"]},
                {"id": f"U_{0x0660 + int(digit):04X}", "text": chr(0x0660 + int(digit))},
            ],
        })
    numeric_rows = [
        {"id": 1, "key": digit_keys},
        {"id": 2, "key": [
            {"id": "U_002E", "text": "."}, {"id": "U_002C", "text": ","},
            {"id": "U_061B", "text": "؛"}, {"id": "U_061F", "text": "؟"},
            {"id": "U_0028", "text": "("}, {"id": "U_0029", "text": ")"},
            {"id": "U_002D", "text": "-"}, {"id": "K_BKSP", "text": "*BkSp*", "width": 120, "sp": 1},
        ]},
        {"id": 3, "key": [
            {"id": "K_SYMBOLS", "text": "ABC", "width": 140, "sp": 1, "nextlayer": "default"},
            {"id": "K_LOPT", "text": "*Menu*", "width": 120, "sp": 1},
            {"id": "K_SPACE", "text": "", "width": 520},
            {"id": "K_ENTER", "text": "*Enter*", "width": 140, "sp": 1},
        ]},
    ]
    layout = {"phone": {"displayUnderlying": False, "fontsize": "1.35em", "layer": [
        {"id": "default", "row": default_rows}, {"id": "numeric", "row": numeric_rows},
    ]}}
    path = ROOT / "keyman" / "source" / "osmanlica_q.keyman-touch-layout"
    path.write_text(json.dumps(layout, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def generate_docs(data: dict) -> None:
    lines = [
        "# Tuş düzeni", "",
        "> Bu dosya `layout/layout.json` kaynağından üretilir.", "",
        "| Türkçe Q tuşu | Normal | Shift | AltGr | Shift+AltGr | Harf |", "|---|---:|---:|---:|---:|---|",
    ]
    for key in data["keys"]:
        lines.append(
            f"| `{key['label']}` | {key['base']} | {key.get('shift', '—')} | "
            f"{key.get('altgr', '—')} | {key.get('shift_altgr', '—')} | {key['name']} |"
        )
    lines.extend(["", "## Harekeler ve rakamlar", "", "| Kısayol | Çıktı | Adı | Arap rakamı |", "|---|---:|---|---:|"])
    for item in data["diacritics"]:
        digit = item["digit"]
        lines.append(f"| `AltGr+{digit}` | {item['mark']} | {item['name']} | `Shift+AltGr+{digit}` → {chr(0x0660 + int(digit))} |")
    path = ROOT / "docs" / "TUS_DUZENI.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def validate(data: dict) -> None:
    ids = [key["id"] for key in data["keys"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate key id")
    missing = set(POSITIONS) - set(ids)
    extra = set(ids) - set(POSITIONS)
    if missing or extra:
        raise ValueError(f"Key set mismatch. Missing={sorted(missing)} extra={sorted(extra)}")
    for key in data["keys"]:
        for field in ("base", "shift", "altgr", "shift_altgr"):
            value = key.get(field)
            if value is not None and len(value) != 1:
                raise ValueError(f"{key['id']}.{field} is not one Unicode scalar")


def main() -> None:
    data = json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))
    validate(data)
    generate_klc(data)
    generate_keyman(data)
    generate_touch_layout(data)
    generate_docs(data)
    print(f"Generated keyboard sources for {data['name']} {data['version']}")


if __name__ == "__main__":
    main()
