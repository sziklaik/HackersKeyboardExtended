#!/usr/bin/env python3
"""Check v4 activity themes and numeric popup characters."""
import sys
import zipfile
from verify_v1_preferences import chunks, string_pool, u16, u32, value

ANDROID = "http://schemas.android.com/apk/res/android"
HK = "http://schemas.android.com/apk/res-auto"
POPUPS = {
    "0": "⁰⅒ⁿ∅",
    "1": "¹½⅓¼⅕⅙⅐⅛⅑",
    "2": "²⅔⅖",
    "3": "³¾⅗⅜",
    "4": "⁴⅘",
    "5": "⁵⅚⅝",
    "6": "⁶",
    "7": "⁷⅞",
    "8": "⁸",
    "9": "⁹"
}
ACTIVITIES = {"Main", "LatinIMESettings", "InputLanguageSelection", "PrefScreenActions", "PrefScreenView", "PrefScreenFeedback"}

def elements(data):
    strings = []
    for kind, header, size, pos in chunks(data, u16(data, 2), len(data)):
        if kind == 1:
            strings = string_pool(data, pos)
        elif kind == 0x102:
            name = strings[u32(data, pos + 20)]
            start = pos + 16 + u16(data, pos + 24)
            stride, count = u16(data, pos + 26), u16(data, pos + 28)
            attrs = {}
            for i in range(count):
                a = start + i * stride
                ns = u32(data, a)
                namespace = "" if ns == 0xffffffff else strings[ns]
                attrs[namespace, strings[u32(data, a + 4)]] = value(data, a + 12, strings)
            yield name, attrs

def main(apk):
    with zipfile.ZipFile(apk) as z:
        themes = {}
        for tag, attrs in elements(z.read("AndroidManifest.xml")):
            if tag == "activity":
                name = attrs[ANDROID, "name"][1].split(".")[-1]
                themes[name] = attrs.get((ANDROID, "theme"))
        for name in sorted(ACTIVITIES):
            assert themes.get(name) == (1, 0x0103006b), (name, themes.get(name))
        print("All six v4 activity themes match the reference.")
        for path in ("res/xml/kbd_symbols.xml", "res/xml-en/kbd_symbols.xml"):
            observed = {}
            for tag, attrs in elements(z.read(path)):
                if tag != "Key":
                    continue
                label = attrs.get((HK, "keyLabel"))
                if label is not None and label[0] == 3 and label[1] in POPUPS:
                    popup = attrs[HK, "popupCharacters"]
                    assert popup == (3, POPUPS[label[1]]), (path, label, popup)
                    assert attrs[HK, "popupKeyboard"][0] == 1, (path, label)
                    observed[label[1]] = popup[1]
            assert observed == POPUPS, (path, observed)
            print(f"{path}: all 10 numeric popups match.")

if __name__ == "__main__":
    main(sys.argv[1])
