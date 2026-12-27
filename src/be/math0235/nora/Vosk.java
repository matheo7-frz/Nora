package be.math0235.nora;
final class Vosk {
    static boolean ok;
    static { try { System.loadLibrary("vosk"); } catch (Throwable t) {} try { System.loadLibrary("nora"); ok = true; } catch (Throwable t) {} }
    static native long model(String path);
    static native int word(long model, String w);
    static native long rec(long model, String grammar);
    static native void words(long r);
    static native int feed(long r, short[] pcm, int n);
    static native String partial(long r);
    static native String result(long r);
    static native String fin(long r);
    static native void reset(long r);
    static native void free(long r);
}
