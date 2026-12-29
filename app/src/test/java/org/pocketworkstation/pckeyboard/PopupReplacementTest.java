package org.pocketworkstation.pckeyboard;

import android.view.inputmethod.ExtractedText;
import android.view.inputmethod.ExtractedTextRequest;
import android.view.inputmethod.InputConnectionWrapper;

import org.junit.Test;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.fail;

public class PopupReplacementTest {
    private static class Editor extends InputConnectionWrapper {
        ExtractedText snapshot = new ExtractedText();
        String calls = "";
        boolean accept = true;

        Editor(int offset, int start, int end) {
            super(null, false);
            snapshot.startOffset = offset;
            snapshot.selectionStart = start;
            snapshot.selectionEnd = end;
        }

        @Override public ExtractedText getExtractedText(ExtractedTextRequest request, int flags) {
            return snapshot;
        }

        @Override public boolean setComposingRegion(int start, int end) {
            calls += "region(" + start + "," + end + ")";
            return accept;
        }

        @Override public boolean commitText(CharSequence text, int cursor) {
            calls += "commit(" + text + "," + cursor + ")";
            return true;
        }

        @Override public boolean setSelection(int start, int end) {
            fail("Popup replacement must not move the selection");
            return false;
        }

        @Override public boolean deleteSurroundingText(int before, int after) {
            fail("Popup replacement must not delete text");
            return false;
        }
    }

    @Test public void replacesJustTheTypedCharacter() {
        Editor editor = new Editor(0, 3, 3);
        EditingUtil.replaceTypedCharacter(editor, 'é');
        assertEquals("region(2,3)commit(é,1)", editor.calls);
    }

    @Test public void includesSelectedCompletionInEitherDirectionWithOffset() {
        for (int start : new int[] {1, 11}) {
            Editor editor = new Editor(8, start, 12 - start);
            EditingUtil.replaceTypedCharacter(editor, 'é');
            assertEquals("region(8,19)commit(é,1)", editor.calls);
        }
    }

    @Test public void skipsMissingAndInvalidCursors() {
        EditingUtil.replaceTypedCharacter(null, 'é');
        Editor missing = new Editor(0, 1, 1);
        missing.snapshot = null;
        for (Editor editor : new Editor[] {missing, new Editor(0, 0, 0), new Editor(0, 4, 0),
                new Editor(8, -1, 1), new Editor(8, 1, -1)}) {
            EditingUtil.replaceTypedCharacter(editor, 'é');
            assertEquals("", editor.calls);
        }
    }

    @Test public void rejectedRegionDoesNotAppendOrRetry() {
        Editor editor = new Editor(0, 1, 1);
        editor.accept = false;
        EditingUtil.replaceTypedCharacter(editor, 'é');
        assertEquals("region(0,1)", editor.calls);
    }

    @Test public void unsupportedRegionDoesNotAppendOrRetry() {
        Editor editor = new Editor(0, 1, 1) {
            @Override public boolean setComposingRegion(int start, int end) {
                throw new UnsupportedOperationException();
            }
        };
        EditingUtil.replaceTypedCharacter(editor, 'é');
        assertEquals("", editor.calls);
    }
}
