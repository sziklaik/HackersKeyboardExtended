#!/usr/bin/env python3
"""Check all Extended UI translations before building and in the signed APK."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

from verify_v1_preferences import string_pool, u16

RES = Path(__file__).resolve().parents[1] / 'app/src/main/res'
LOCALES = """
ar bg bg-rST ca cs da de de-rNE el en-rGB es es-rLA es-rUS fa fi fr fr-rCA he
hr hu in it iw ja ko lt lv nb nl pl pt pt-rPT rm ro ru sk sl sr sv th tl tr uk
vi zh-rCN zh-rTW
""".split()


def read(locale):
    folder = RES / ('values-' + locale if locale else 'values')
    result = {}
    for filename in ('strings.xml', 'extended.xml'):
        path = folder / filename
        if not path.exists():
            continue
        for node in ET.parse(path).getroot():
            key = node.get('name')
            if not key or node.get('translatable') == 'false':
                continue
            if key in result:
                raise ValueError(f'{path}: duplicate {key}')
            result[key] = node
    return result


def text(node):
    return ''.join(node.itertext()).strip().strip('"')


def check(locale, default, translations):
    for key, original in default.items():
        localized = translations.get(key)
        if localized is None or localized.tag != original.tag:
            raise ValueError(f'{locale}: missing or mistyped {key}')
        if original.tag == 'string-array':
            if len(original) != len(localized):
                raise ValueError(f'{locale}: incorrect item count in {key}')
            pairs = zip(original, localized)
        else:
            pairs = [(original, localized)]
        for source, target in pairs:
            if text(source) and not text(target):
                raise ValueError(f'{locale}: empty translation in {key}')
            if sorted(re.findall(r'%(?:\d+\$)?[sd]', text(source))) != sorted(
                    re.findall(r'%(?:\d+\$)?[sd]', text(target))):
                raise ValueError(f'{locale}: format arguments differ in {key}')


def main(apk=None):
    default = read('')
    pool = None
    if apk:
        with zipfile.ZipFile(apk) as archive:
            table = archive.read('resources.arsc')
        pool = set(string_pool(table, u16(table, 2)))
    for locale in LOCALES:
        # Regional variants inherit the language resource, English uses the default.
        language = locale.split('-')[0]
        labels = default.copy() if language == 'en' else read(language)
        if language != locale:
            labels.update(read(locale))
        check(locale, default, labels)
        slide = [text(item).replace("\\'", "'") for item in labels['slide_keys_entries']]
        if len(slide) != 7 or len(set(slide)) != 7:
            raise ValueError(f'{locale}: missing or duplicate sliding key choices')
        if pool is not None:
            if not set(slide[-2:]).issubset(pool):
                raise ValueError(f'{locale}: missing a packaged slide popup option')
            for name in ('main_setup_settings', 'title_touch_down', 'title_disable_web_tab',
                         'title_vertical_correction', 'title_slide_keys', 'help_layouts'):
                value = text(labels[name]).replace("\\'", "'")
                if value not in pool:
                    raise ValueError(f'{locale}: {name} missing from packaged string pool')
    for path in [*RES.glob('xml/prefs*.xml'), RES / 'layout/main.xml']:
        for element in ET.parse(path).iter():
            for attr, value in element.attrib.items():
                if attr.split('}')[-1] in ('title', 'summary', 'summaryOn', 'summaryOff', 'text'):
                    if not value.startswith('@'):
                        raise ValueError(f'{path}: inline text {value!r}')
    print(f'Checked {len(default)} string and array resources for {len(LOCALES)} locales.')
    if pool is not None:
        print('Found setup, help and Extended preference labels in the signed APK.')


if __name__ == '__main__':
    main(*sys.argv[1:])
