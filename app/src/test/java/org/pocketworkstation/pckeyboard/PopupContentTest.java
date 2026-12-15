package org.pocketworkstation.pckeyboard;

import org.junit.After;
import org.junit.Test;

import static org.junit.Assert.assertEquals;

public class PopupContentTest {
    private static final int ADD_SHIFTED = Keyboard.POPUP_ADD_SHIFT;
    private static final int ADD_UPPER = ADD_SHIFTED | Keyboard.POPUP_ADD_CASE;
    private static final int ADD_SELF = ADD_UPPER | Keyboard.POPUP_ADD_SELF;
    private final int savedFlags = LatinIME.sKeyboardSettings.popupKeyboardFlags;

    @After
    public void restoreSettings() {
        LatinIME.sKeyboardSettings.popupKeyboardFlags = savedFlags;
    }

    private static String popup(char primary, String shift, String alternates,
                                boolean shifted, int flags) {
        Keyboard.Key key = new Keyboard.Key(new Keyboard.Row(null));
        key.codes = new int[] { primary };
        key.shiftLabel = shift;
        key.popupCharacters = alternates;
        LatinIME.sKeyboardSettings.popupKeyboardFlags = flags;
        return key.getPopupKeyboardContent(false, shifted, true);
    }

    @Test
    public void altSymbolsOnlyShowRealAlternates() {
        for (int flags : new int[] { 0, ADD_SHIFTED, ADD_UPPER }) {
            assertEquals("", popup('√', null, null, true, flags));
            assertEquals("", popup('×', null, null, true, flags));
            assertEquals("≠≈∞", popup('=', null, "≠≈∞", true, flags));
        }
    }

    @Test
    public void addSelfIncludesTheActiveSymbolExactlyOnce() {
        assertEquals("√", popup('√', null, null, true, ADD_SELF));
        assertEquals("=≠≈∞", popup('=', null, "≠≈∞", true, ADD_SELF));
    }

    @Test
    public void distinctShiftVariantsAreStillAvailable() {
        assertEquals("#³", popup('3', "#", "³", false, ADD_SHIFTED));
        assertEquals("3³", popup('3', "#", "³", true, ADD_SHIFTED));
        assertEquals("#3³", popup('3', "#", "³", true, ADD_SELF));
    }
}
