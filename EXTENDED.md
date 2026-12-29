# Hacker's Keyboard Extended — v1 reconstruction

Development candidate reconstructed from the historical Extended v1 APK on upstream Hacker's Keyboard 1.41.1 (commit `0e1a65fe37b70dcb0f6b4e0e49cd8a9a23011d46`).
Original project and license are retained.

- Touch-down typing (enabled by default).
- Inward slide opens the secondary-character popup; period supports both directions.
- Three secondary-character replacement options, default delete-then-type.
- Adjustable vertical touch correction from 0 to 16 dp, default 8 dp.
- Historical v1 defaults and shift timing retained where identified.

Version: `v1.41.1-extended.1`, versionCode 1041002, original application ID unchanged.

This is a reconstruction candidate, not a verified release. The reference APK SHA-256 is `bfe9244fdd126f1f0720bd51fd893dabf011cf36a61464d5a069a5299bf6fde3`. The source uses named helpers rather than overwriting unrelated methods. EditingUtil.getCursorPosition has package visibility instead of the reference DEX's private visibility, which is necessary for Java source compilation and may change historical composing-region failure behavior. Full APK comparison and device testing remain required. Do not treat this branch as a release.

## Reference-APK parity corrections

The first successful CI APK was compared directly with the historical v1 APK. The reference DEX, rather than the upstream behavior, now determines popup nearest-key selection (no distance cutoff; raw vertical correction), hysteresis comparison, multitouch Shift transitions, preview timer cancellation, and the missing settings-key preference fallback. The Hungarian alternate-character table and two background selector priorities match the reference resources. Three Sinhala strings retain the reference's literal spaces. The reference native binaries identify NDK r18b; CI now targets that toolchain and a stripped, non-debuggable release-mode test APK. The version and ephemeral CI signing key intentionally differ. This is not a claim of byte-for-byte or fully tested functional equivalence. The original source-visibility issue in EditingUtil remains intentionally corrected for Java compilation.

## Third parity pass

Compared the historical APK's actual method bodies and branch targets with the second CI APK. Restored the reference's touch-down dispatch method, secondary replacement call chain (measureCps / applyTypedAlternatives / showCorrections), static shift refresh method, voice mode fallback, and literal string preference defaults. Popup direction and hysteresis were rechecked: the existing left/right and period logic and strict less-than threshold agree with the reference. Inlined the popup listener's replacement dispatch. The compact space width is adjusted toward the reference AAPT fraction. DEX integrity is checked before re-signing with the CI test key. The native 32-bit libraries contain different embedded paths from the host NDK static runtime; ARM64 and x86_64 .text/.rodata already matched. Rebuilding does not use any copied reference binary. The original access-visibility defect remains corrected for compilable Java; byte-for-byte identity is not claimed.

## Preference regression fixes

Direct comparison of the original and the latest compiled Android binary XML identified three concrete issues: the two numeric-looking string defaults contained literal quotes, and the replacement selector had lost its entryValues attribute. Dedicated string resources now supply the exact persisted values (8 and 0); the three replacement values are restored. CI checks the resolved values and their types directly in the built APK, including the touch-down dependency. This adds two named string resources intentionally rather than patching compiled XML. The original DEX private-access defects are not reproduced; the extra packaged upstream debug/layout assets and host-dependent native linker differences are not evidence of equivalent runtime behavior. Device testing is still needed.

## Historical signing compatibility

CI now signs the rebuilt release APK exclusively with APK Signature Scheme v1 (JAR signing), using the public AOSP testkey from the pinned android-9.0.0_r1 source tag. The original signer certificate SHA-256 fingerprint is `a40da80a59d170caa950cf15c18c454d47a39b26989d8b640ecd745ba71bf5dc`. CI checks the certificate fingerprint, v1 signature validity and absence of an APK Signing Block before uploading the signed APK. The interim Android Debug signature is no longer used. This restores certificate compatibility with the historical Extended APK; actual device update testing is still required. AOSP testkey is public and does not provide exclusive publisher authentication. No private project-specific signing key is committed.

## Extended v2 reconstruction

The published v1 tag remains on `a677a6c066a05f451adb5646379a9986fb20908b`. The uploaded original v2 APK (SHA-256 `7954d05dd38452af1a54779a490f6a7dfeff66030e206b2c1b43fd99f45e169a`) was directly compared with the historical v1 APK. Every non-signature ZIP entry except classes.dex is identical. Both DEX files have identical string, type, prototype, field and method identifiers; only five method bodies differ, including a compiler-generated access bridge. The DEX integrity fields are valid in both originals.

- LatinIME.handleCharacter restores updateShiftKeyState(getCurrentInputEditorInfo()) immediately after committing the character.
- PointerTracker.getPreviewText records the Shift state before repeatKey, using the existing mPreviewLabel length as in the original v2. The historical getStartY repurposing is retained.
- Both long-press and slide popup paths use openPopupWithPressShift, the source-level equivalent of the patched access$200 bridge. The exact odd-state test (state & 1), temporary SHIFT_ON and subsequent SHIFT_OFF are retained.
- LatinKeyboardBaseView.shouldDrawIconFully returns false, matching the original v2's intrinsic-size icon rendering.

The version advances to v1.41.1-extended.2 (1041003). The package ID and AOSP testkey v1-only signing policy are unchanged. The v1 preference regression checks remain active. No reference DEX, resources or native binaries are copied into the rebuilt application. The new APK must be compared and device-tested before creating the v2 release.

## Extended v3 reconstruction

The published v2 source commit is `dcf765a40fe2620c46e1959aeebd891826bb21ea`. The uploaded original v3 APK has SHA-256 `77493eebe5725abee447d02cf97d1469acc05cee561a2988700577cd40d76a87`. Direct ZIP and DEX comparison against the historical v2 APK identified three changed method bodies (1150 of 1153 application method disassemblies unchanged), one method access flag change, one XML preference change, and removal of eleven dependency version markers from META-INF. The original resource table and four native libraries are byte-identical across v2 and v3.

- The popup listener dispatches negative action codes directly and removes the preceding character for the historical KEYCODE_OPTIONS (-100) path in touch-down mode.
- The selected replacement method is used regardless of editor type: delete-and-type in a batch, select-and-replace with normalized selection bounds, or composing-region replacement using the extracted selection bounds. Values >= 2 take the composing-region path; the historical fallback literal is "12". The XML default is "2".
- LatinIME.applyTypedAlternatives uses the same fallback and >= 2 test.
- Direct long-press actions call the same popup listener with coordinates 0, 0, including 0-to-plus on phone keyboards. A source-level listener factory replaces the original DEX's direct construction of a compiler-generated anonymous class.
- EditingUtil.getCursorPosition is public static as in the v3 reference.
- Gradle omits the eleven dependency version markers removed in v3. Existing preference, signing and APK metadata checks are retained; the preference checker expects replacement default 2 for v3.

Version: v1.41.1-extended.3 (1041004). The package ID and original AOSP testkey v1-only signing policy are unchanged. Existing user preferences are not forcibly migrated. No original APK binary contents are copied into the rebuilt APK. The result requires comparison and device testing before release.

## Extended v4 reconstruction

The published v3 source commit is `11fe770f4d573ef901fdda802781eddd6c45c3a7`. The uploaded original v4 APK SHA-256 is `10a845a5e095c9117dbe05c9907c039bfea791640319901d5db9bb663a12aabc`. Direct ZIP comparison found 740 of 747 entries identical, including all four native libraries and the entire resource table. The other entries are classes.dex, AndroidManifest.xml, two numeric symbol layouts, and the three JAR signature files. Both original DEX headers are valid; the signer certificate is unchanged and no APK Signing Block is present.

The historical v4 DEX has 1096 application method definitions with class data compared with 1153 in v3. Of the 1096 common methods, 1079 disassemble identically and 17 have changed instructions. The source reconstruction removes the sudden-jump event filter and its four fields, unused autoplay helpers, old character-buffer logging, unused delayed Shift-update and replacement-history stubs, text-entry state logging, unused contacts dictionary, and other unused helpers identified by comparison. The input connection summary is restored in onResume. The six activities use the exact historical framework theme (Theme.Holo, 0x0103006b). Both symbol layouts contain the ten reference numeric popup strings. The previous v3 replacement behavior and preference defaults remain unchanged.

The original v4 also pruned unused code in dependency classes and removed DEX debug-info sections. This reconstruction retains compiler-generated R/BuildConfig classes and normal dependency packaging; it does not patch generated DEX class data, manually delete library methods, or attempt to reproduce the original binary shrinker. No APK binaries are copied into the source. Automated checks verify the compiled activity themes, numeric popups, preferences, original testkey certificate, v1-only signing, and version metadata. Version v1.41.1-extended.4, code 1041005. Full comparison of the rebuilt APK and device testing remain required.

## Extended v5 beta 1

On the second symbols page (`?123` → `ALT`), **Add shifted** and **Add upper** now exclude the character the key already types. Holding `√` opens no popup. Holding `=` offers `≠≈∞`. **Add self** still includes the current character once.

This beta uses `v1.41.1-extended.5-beta.1` (1041006) and keeps the v4 package ID, signing configuration and shrink-only build.

## Extended v5 beta 2

Enable **Settings → Key layout options → Disable Tab key** to use the normal 4-row layout in web text fields. The option defaults to off. Web-specific autocorrection rules are unchanged. Tab remains available on the second symbols page and the 5-row layouts.

Version `v1.41.1-extended.5-beta.2` (1041007) retains the beta 1 popup fixes, package ID, signing and build settings.

## Extended v5 beta 3

The setup screen, keyboard preferences, option lists, help, notifications and feedback messages use Android resources across the existing 46 locale variants. The setup page scrolls to accommodate longer translations. Switching layouts does not change the interface language. The theme preferences now use their own screen title.

Version `v1.41.1-extended.5-beta.3` (1041008) keeps the existing preference keys, values, defaults, keyboard layouts, application ID and signing configuration. CI checks the language resources and looks for representative translations in the APK. These checks do not assess writing quality or on-device layout.

## Extended v5 beta 4

Touch-down typing uses a direct `InputConnection.setComposingRegion` call for all single-character replacements. It includes a selected completion in either direction. If no valid range is available or the editor rejects the region, the keyboard skips the commit. There is no selection or deletion fallback. The replacement selector, its translations and the legacy fallback path have been removed. The existing touch-down switch is cached with the other live preferences.

Version `v1.41.1-extended.5-beta.4` (1041009) retains the package ID, API 14 minimum, signing configuration and keyboard layouts. A previously saved replacement choice has no effect.

## Extended v5 beta 5

The new **Sliding key events** choice opens a popup on an inward slide only for letter keys with another letter in their popup. The layout loader records this once per key while preparing popup characters. Case alone does not count. A blocked slide keeps the original key in both typing modes. Long presses and popup contents are unchanged.

The new default is `16`. The original unrestricted mode keeps its value `8`, including the period shortcut in both directions. Existing saved values are preserved. The settings screen and input service share the same default. The new choice is translated across all 46 locale variants.

Version `v1.41.1-extended.5-beta.5` (1041010) keeps the package ID, API 14 minimum and signing configuration.

## Extended v5

The stable release uses the same keyboard code, layouts and translations as v5 beta 5. Version `v1.41.1-extended.5` (1041011) updates v4 and all v5 betas in place. The package ID, API 14 minimum, target API 26, four native ABIs, code shrinking and v1 signing with the public AOSP testkey are unchanged.

### Changes since v4

#### Slide to type alternate letters

- **Open popup by sliding toward center (letter variants only)** is the new default under **Key behavior settings → Sliding key events**. An inward slide opens a popup only on a letter key that offers a different letter. A change of case, a digit or a symbol alone does not qualify. Letters such as **ß**, **ø** and **ł** qualify when offered on **s**, **o** and **l**.
- A blocked slide keeps the original letter in both touch-down and release typing. On the Hungarian four-row layout, sliding from **q** keeps **q**. Hold **q** for **1**. Sliding from **e** still shows **3é** in the same positions as a long press. The new mode leaves the full popup intact.
- **Upgrading from v4?** Your saved slide setting stays selected. Choose the last entry in **Sliding key events** to enable the new mode. The original unrestricted option still opens number and punctuation popups, including slides in either direction on the period key.
- The keyboard and settings screen now share the same default before you first open settings. The keyboard checks for letter variants once per key when loading the layout.

#### Touch-down typing

- Single-character replacements now use Android’s composing region directly. The replacement covers the character just typed and any selected completion, such as a browser’s suggested URL suffix, in either selection direction.
- Removed **Secondary character replacement**, its translated labels and the two methods that deleted or selected text before replacing it. The keyboard ignores any saved choice for this setting.
- If an editor provides no usable cursor position or rejects the composing region, the keyboard skips the replacement. It does not retry by deleting or selecting text. In an incompatible editor, turn off **Touch-down mode** to type on release.
- The keyboard now keeps the touch-down setting in memory and updates it when you change it. This removes repeated preference reads during typing. The old reflection and fallback code has also been removed.

#### Web fields and symbol keys

- **Key layout options → Disable Tab key** is new and off by default. Turn it on to use the normal four-row layout in web text fields, restoring the wider spacebar. Web autocorrection rules and the dedicated Tab keys on **?123 → ALT** and five-row layouts are unchanged.
- Fixed duplicate characters in symbol popups. On **?123 → ALT**, **Add shifted** and **Add upper** now exclude the character the key already types. Holding **√** no longer opens a popup containing only **√**. Holding **=** offers **≠≈∞**. **Add self** still includes the current character once.

#### Language, setup and notifications

- Completed interface translations across **46 language and regional variants**. Setup, help, settings, option lists, theme names, messages and notification controls follow Android’s language preferences independently of the typing layout.
- The setup page scrolls and long button labels wrap. The shorter instructions use the same labels as the buttons, including **Choose keyboard** and **Dictionaries**, and show the installed version.
- Corrected the **Theme and label settings** screen title. Localized the four-row and five-row labels, percentage summaries and build labels. The Russian and Bulgarian layout names now use native descriptions.
- The optional keyboard notification refreshes when the system language changes without repeating the alert or registering another receiver.

#### Build and verification

- Added automated tests for popup contents and character replacement, plus checks for translated option lists, packaged labels and preference defaults in the signed APK.
- Updated the project guide with setup instructions, a typing example, default settings and links to releases and the XDA discussion.
