package org.pocketworkstation.pckeyboard;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

import org.junit.After;
import org.junit.Test;
import org.pocketworkstation.pckeyboard.Keyboard.Key;

import static org.junit.Assert.*;

public class WebTabTest {
    private final boolean original = LatinIME.sKeyboardSettings.disableWebTab;

    @After
    public void restoreSettings() {
        LatinIME.sKeyboardSettings.disableWebTab = original;
    }

    private static Key key(char code, int x, int width) {
        Key key = new Key(new Keyboard.Row(null));
        key.codes = new int[] { code };
        key.x = x;
        key.width = width;
        key.height = 50;
        return key;
    }

    @Test
    public void onlyWebRowsWithTheOptionEnabledLoseTab() {
        for (int mode : new int[] { R.id.mode_webentry, R.id.mode_webentry_with_settings_key,
                R.id.mode_normal, R.id.mode_url, R.id.mode_email, R.id.mode_symbols }) {
            for (boolean disabled : new boolean[] { false, true }) {
                LatinIME.sKeyboardSettings.disableWebTab = disabled;
                Key space = key(' ', 300, 300);
                Key tab = key('\t', 600, 100);
                Key dot = key('.', 700, 100);
                Key enter = key('\n', 800, 200);
                List<Key> keys = new ArrayList<Key>(Arrays.asList(space, tab, dot, enter));
                LatinKeyboard.applyWebTabPreference(mode, keys, 0);
                if (disabled && (mode == R.id.mode_webentry
                        || mode == R.id.mode_webentry_with_settings_key)) {
                    assertEquals(Arrays.asList(space, dot, enter), keys);
                    assertTrue(space.isInside(600, 25));
                    assertTrue(space.isInside(699, 25));
                    assertFalse(space.isInside(700, 25));
                } else {
                    assertEquals(Arrays.asList(space, tab, dot, enter), keys);
                    assertEquals(300, space.width);
                }
                assertEquals(700, dot.x);
                assertEquals(800, enter.x);
            }
        }
    }

    @Test
    public void wideTabAndGapBecomePartOfTheSameSpaceKey() {
        LatinIME.sKeyboardSettings.disableWebTab = true;
        Key space = key(' ', 300, 198);
        List<Key> keys = new ArrayList<Key>(Arrays.asList(
                key(',', 200, 100), space, key('\t', 500, 200), key('.', 700, 100)));
        LatinKeyboard.applyWebTabPreference(R.id.mode_webentry, keys, 1);
        assertSame(space, keys.get(1));
        assertEquals(400, space.width);
        assertTrue(space.isInside(499, 25));
        assertTrue(space.isInside(699, 25));
        LatinKeyboard.applyWebTabPreference(R.id.mode_webentry, keys, 1);
        assertEquals(3, keys.size());
        assertEquals('.', keys.get(2).codes[0]);
    }
}
