package org.pocketworkstation.pckeyboard;

import org.junit.After;
import org.junit.Test;

import java.util.Collections;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertTrue;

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

    private static Keyboard.Key topRowKey(char primary, String alternates) {
        Keyboard.Key key = new Keyboard.Key(new Keyboard.Row(null));
        key.codes = new int[] { primary };
        key.edgeFlags = Keyboard.EDGE_TOP;
        key.popupCharacters = alternates;
        key.preparePopupCharacters(Collections.<Character>emptySet());
        return key;
    }

    @Test public void digitAndCaseOnlyPopupsRequireALongPressInLetterMode() {
        Keyboard.Key q = topRowKey('q', "1");
        assertFalse(q.hasLetterVariants);
        assertEquals("1", q.getPopupKeyboardContent(false, false, false));
        assertFalse(topRowKey('q', "1qQ").hasLetterVariants);
        assertFalse(topRowKey('p', "0").hasLetterVariants);
        assertFalse(topRowKey('x', "?!²٣×").hasLetterVariants);
        assertFalse(topRowKey('a', "").hasLetterVariants);
        assertFalse(topRowKey('.', "abc").hasLetterVariants);
    }

    @Test public void mixedPopupsKeepTheirDigitsAndPositions() {
        Keyboard.Key e = topRowKey('e', "3é");
        Keyboard.Key o = topRowKey('o', "9óöő");
        assertTrue(e.hasLetterVariants);
        assertTrue(o.hasLetterVariants);
        assertEquals("3é", e.getPopupKeyboardContent(false, false, false));
        assertEquals("9óöő", o.getPopupKeyboardContent(false, false, false));
        assertEquals("9ÓÖŐ", o.getPopupKeyboardContent(false, true, false));
        o.preparePopupCharacters(Collections.singleton('9'));
        assertTrue(o.hasLetterVariants);
        assertEquals("óöő", o.popupCharacters);
    }

    @Test public void variantsDoNotNeedToBeDecomposableAccents() {
        assertTrue(topRowKey('s', "ß").hasLetterVariants);
        assertTrue(topRowKey('o', "ø").hasLetterVariants);
        assertTrue(topRowKey('l', "ł").hasLetterVariants);
        assertTrue(topRowKey('е', "ё").hasLetterVariants);
        assertTrue(topRowKey('α', "ά").hasLetterVariants);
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
