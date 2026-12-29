#!/usr/bin/env python3
"""Verify the resolved Extended preference defaults in the compiled APK.

No Android SDK or third-party Python modules are needed for this check.
"""
import struct
import sys
import zipfile


def u16(data, pos):
    return struct.unpack_from("<H", data, pos)[0]


def u32(data, pos):
    return struct.unpack_from("<I", data, pos)[0]


def chunks(data, start, end):
    while start < end:
        kind, header, size = struct.unpack_from("<HHI", data, start)
        if header < 8 or size < header or start + size > end:
            raise ValueError(f"Invalid Android resource chunk at {start}")
        yield kind, header, size, start
        start += size


def string_pool(data, pos):
    count, flags, start = u32(data, pos + 8), u32(data, pos + 16), u32(data, pos + 20)
    header = u16(data, pos + 2)
    result = []
    for index in range(count):
        q = pos + start + u32(data, pos + header + 4 * index)
        if flags & 0x100:
            # UTF-8 pool: UTF-16 character count, then UTF-8 byte count.
            for _ in range(2):
                size = data[q]
                q += 1
                if size & 0x80:
                    size = ((size & 0x7f) << 8) | data[q]
                    q += 1
            result.append(data[q:q + size].decode("utf-8"))
        else:
            size = u16(data, q)
            q += 2
            if size & 0x8000:
                size = ((size & 0x7fff) << 16) | u16(data, q)
                q += 2
            result.append(data[q:q + 2 * size].decode("utf-16le"))
    return result


def value(data, pos, strings):
    kind = data[pos + 3]
    number = u32(data, pos + 4)
    return (kind, strings[number] if kind == 3 else number)


def default_resources(data):
    strings = string_pool(data, u16(data, 2))
    names, values = {}, {}
    for kind, header, size, pos in chunks(data, u16(data, 2), len(data)):
        if kind != 0x200:
            continue
        package = u32(data, pos + 8)
        types = string_pool(data, pos + u32(data, pos + 268))
        keys = string_pool(data, pos + u32(data, pos + 276))
        for kind, header, size, q in chunks(data, pos + header, pos + size):
            if kind != 0x201:
                continue
            type_id = data[q + 8]
            if types[type_id - 1] not in ("string", "array"):
                continue
            if any(data[q + 24:q + header]):
                # Only the unqualified default configuration is needed.
                continue
            if data[q + 9]:
                raise ValueError("Unexpected sparse resource table")
            count, start = u32(data, q + 12), u32(data, q + 16)
            for i in range(count):
                off = u32(data, q + header + 4 * i)
                if off == 0xffffffff:
                    continue
                a = q + start + off
                rid = package << 24 | type_id << 16 | i
                names[rid] = types[type_id - 1] + "/" + keys[u32(data, a + 4)]
                entry_header = u16(data, a)
                if u16(data, a + 2) & 1:
                    n = u32(data, a + 12)
                    values[rid] = (0x100, tuple(value(data, a + entry_header + 12 * j + 4, strings) for j in range(n)))
                else:
                    values[rid] = value(data, a + entry_header, strings)
    return names, values


def preferences(data):
    result = {}
    strings = []
    namespace = "http://schemas.android.com/apk/res/android"
    for kind, header, size, pos in chunks(data, u16(data, 2), len(data)):
        if kind == 1:
            strings = string_pool(data, pos)
        elif kind == 0x102:
            start = pos + 16 + u16(data, pos + 24)
            stride, count = u16(data, pos + 26), u16(data, pos + 28)
            attrs = {}
            for i in range(count):
                a = start + i * stride
                ns = u32(data, a)
                if ns != 0xffffffff and strings[ns] == namespace:
                    attrs[strings[u32(data, a + 4)]] = value(data, a + 12, strings)
            if attrs.get("key", (None, None))[0] == 3:
                result[attrs["key"][1]] = attrs
    return result


def main(apk):
    with zipfile.ZipFile(apk) as z:
        names, values = default_resources(z.read("resources.arsc"))
        prefs = preferences(z.read("res/xml/prefs.xml"))

    def resolve(item):
        kind, val = item
        if kind == 1:
            return resolve(values[val])
        if kind == 0x100:
            return tuple(resolve(v) for v in val)
        if kind != 3:
            raise ValueError(f"Expected string, found value type {kind}")
        return val

    slide = prefs["pref_slide_keys_int"]
    if resolve(slide["defaultValue"]) != "16":
        raise ValueError("Slide popups must default to keys with letter variants")
    if resolve(slide["entryValues"]) != ("0", "1", "2", "3", "4", "8", "16"):
        raise ValueError("Unexpected slide modes or changed preference order")
    labels = resolve(slide["entries"])
    if len(labels) != 7 or labels[-2:] != (
            "Open popup by sliding toward center",
            "Open popup by sliding toward center (letter variants only)"):
        raise ValueError("Missing or misplaced slide popup choices")
    if resolve(prefs["keyboard_vertical_correction"]["defaultValue"]) != "8":
        raise ValueError("Vertical touch correction must default to the string 8")
    removed = {"string/title_replacement", "string/extended_replace_text_default",
               "array/popup_replace_method_entries", "array/popup_replace_method_values"}
    if "replaceText" in prefs or removed.intersection(names.values()):
        raise ValueError("Obsolete replacement selector or resources found in APK")
    if prefs["compactModeEnabled"].get("defaultValue") != (18, 0xffffffff):
        raise ValueError("Touch-down mode must default to true")
    web_tab = prefs["pref_disable_web_tab"]
    if web_tab.get("defaultValue") != (18, 0) or "dependency" in web_tab:
        raise ValueError("Disable Tab key must default to off and work in both typing modes")
    if resolve(web_tab["title"]) != "Disable Tab key":
        raise ValueError("Incorrect Web Tab preference title")
    print("All Extended preference checks passed.")


if __name__ == "__main__":
    main(sys.argv[1])
