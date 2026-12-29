# Hacker's Keyboard Extended

Hacker's Keyboard Extended is a fork of [Hacker's Keyboard 1.41.1](https://github.com/klausw/hackerskeyboard) for Android. It keeps the PC-style layouts and adds **touch-down typing** and **slide-to-open character popups**.

With the default settings, a character appears as soon as you touch its key. You can then slide to choose an alternate character without waiting for a long press.

**[Download v5 (APK)](https://github.com/sziklaik/HackersKeyboardExtended/releases/download/v5/HackersKeyboardExtended-v5.apk)** · [Changes since v4](https://github.com/sziklaik/HackersKeyboardExtended/releases/tag/v5) · [All releases and source code](https://github.com/sziklaik/HackersKeyboardExtended/releases) · [XDA discussion and changelog](https://xdaforums.com/t/4800778/)

## How to type an accented letter

On the English QWERTY layout, touch **e**. The keyboard types **e** immediately. To type **é**, keep your finger on the screen and slide right toward **r**. When the popup opens, move to **é** and lift your finger. The keyboard replaces the **e** with **é** in the same gesture.

Slide horizontally toward the center of the keyboard along the same row. The default **Letter variants only** mode opens a popup when a letter key offers another letter, ignoring case. On the Hungarian four-row layout, sliding from **q** keeps **q**, while sliding from **e** opens the same **3é** popup as a long press. Hold **q** to type **1**.

Upgrading preserves your saved **Sliding key events** choice. To enable the new mode, select **Open popup by sliding toward center (letter variants only)** under **Key behavior settings → Sliding key events**. The original unrestricted option still works on digit and punctuation popups, including slides in either direction on the **period** key.

## Settings

| Setting | What it does | Default |
| --- | --- | --- |
| Touch-down mode | Enters characters when you touch a key. Turn it off to type on release. | On |
| Sliding key events | Controls what happens when you slide from one key to another. | Open popup by sliding toward center (letter variants only) |
| Vertical touch correction | Adjusts the vertical touch offset from 0 to 16 dp. | 8 dp |
| Disable Tab key | Uses the normal 4-row layout in web text fields. Available under **Key layout options**. | Off |

In v5, touch-down typing always uses Android’s composing region to replace the first character and any selected completion, such as a browser’s suggested URL suffix. Earlier replacement preferences are ignored. If an editor cannot provide the cursor position or rejects the region, turn off **Touch-down mode** to type on release.

## Interface language

The interface follows the Android language preferences. The 46 existing language and region variants share translations where appropriate. English is the fallback. Switching typing layouts with the space bar does not switch the settings language.

Run `python3 tools/verify_localizations.py` to check translations, list lengths and format arguments. Pass the signed APK path to check packaged labels as well.

## Installation

You can install v5 over v4 or any v5 beta and keep your settings.

For a new installation, download the APK from [GitHub Releases](https://github.com/sziklaik/HackersKeyboardExtended/releases/latest), install it, then enable Hacker's Keyboard in Android's keyboard settings and select it as your input method.

Extended uses the same package name as the original Hacker's Keyboard (`org.pocketworkstation.pckeyboard`). The two versions cannot be installed side by side. Extended v1–v5 use the public AOSP testkey. Each release lists the APK's SHA-256 checksum.

## Credits and license

Based on [Hacker's Keyboard](https://github.com/klausw/hackerskeyboard) by Klaus Weidner and the Android Open Source Project keyboard. Licensed under the [Apache License 2.0](LICENSE).
