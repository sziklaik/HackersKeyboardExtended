# Hacker's Keyboard Extended

Hacker's Keyboard Extended is a fork of [Hacker's Keyboard 1.41.1](https://github.com/klausw/hackerskeyboard) for Android. It keeps the PC-style layouts and adds **touch-down typing** and **slide-to-open character popups**.

With the default settings, a character appears as soon as you touch its key. You can then slide to choose an alternate character without waiting for a long press.

**[Download v4 (APK)](https://github.com/sziklaik/HackersKeyboardExtended/releases/download/v4/HackersKeyboardExtended-v4.apk)** · [All releases and source code](https://github.com/sziklaik/HackersKeyboardExtended/releases) · [XDA discussion and changelog](https://xdaforums.com/t/4800778/)

## How to type an accented letter

On the English QWERTY layout, touch **e**. The keyboard types **e** immediately. To type **é**, keep your finger on the screen and slide right toward **r**. When the popup opens, move to **é** and lift your finger. The keyboard replaces the **e** with **é** in the same gesture.

For other keys with alternate characters, slide horizontally toward the center of the keyboard along the same row. The **period** key accepts a slide in either direction. You can also open a popup by holding the key.

## Settings

| Setting | What it does | Default |
| --- | --- | --- |
| Touch-down mode | Enters characters when you touch a key. Turn it off to type on release. | On |
| Sliding key events | Controls what happens when you slide from one key to another. | Open popup by sliding toward center |
| Secondary character replacement | Chooses how a popup character replaces the one already typed in touch-down mode. | Composing-region replacement |
| Vertical touch correction | Adjusts the vertical touch offset from 0 to 16 dp. | 8 dp |
| Disable Tab key (v5 beta 2) | Expands the 4-row spacebar into the Tab key’s position in web text fields. Available under **Key layout options**. | Off |

If an app leaves the original character in place, try **Select previous, then replace** or **Delete previous, then type secondary** under **Secondary character replacement**.

## Installation

Download the APK from [GitHub Releases](https://github.com/sziklaik/HackersKeyboardExtended/releases/latest), install it, then enable Hacker's Keyboard in Android's keyboard settings and select it as your input method.

Extended uses the same package name as the original Hacker's Keyboard (`org.pocketworkstation.pckeyboard`). The two versions cannot be installed side by side. Extended v1–v4 use the public AOSP testkey. Each release lists the APK's SHA-256 checksum.

## Credits and license

Based on [Hacker's Keyboard](https://github.com/klausw/hackerskeyboard) by Klaus Weidner and the Android Open Source Project keyboard. Licensed under the [Apache License 2.0](LICENSE).
