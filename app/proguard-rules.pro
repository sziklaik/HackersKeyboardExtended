# Extended v4: shrink unreachable code only.
# Keep the already-tested execution logic and original identifiers.
-dontoptimize
-dontobfuscate

# BinaryDictionary registers these native methods by name and descriptor
# in JNI_OnLoad (RegisterNatives). The shrinker cannot see those references.
-keep class org.pocketworkstation.pckeyboard.BinaryDictionary {
    native <methods>;
}

# The Android framework instantiates this class from the manifest.
-keep class org.pocketworkstation.pckeyboard.LatinIMEBackupAgent {
    public <init>();
}

# Custom keyboard views and preferences are also created reflectively
# from XML, including constructors not referenced directly from Java.
-keep class org.pocketworkstation.pckeyboard.** extends android.view.View {
    <init>(android.content.Context);
    <init>(android.content.Context, android.util.AttributeSet);
    <init>(android.content.Context, android.util.AttributeSet, int);
    <init>(android.content.Context, android.util.AttributeSet, int, int);
}
-keep class org.pocketworkstation.pckeyboard.** extends android.preference.Preference {
    <init>(android.content.Context);
    <init>(android.content.Context, android.util.AttributeSet);
    <init>(android.content.Context, android.util.AttributeSet, int);
    <init>(android.content.Context, android.util.AttributeSet, int, int);
}
