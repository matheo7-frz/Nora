package be.math0235.nora;

import java.io.*;
import java.net.*;
import java.util.*;
import java.util.zip.*;

/** L'oreille de Nora : écoute « Dis Nora » en continu, sur le téléphone, sans internet. Aucun son n'est enregistré ni envoyé. */
public class Ear {
    public interface Mic { boolean open(); int read(short[] b); void close(); }
    public interface Out { void wake(); void partial(String t); void text(String t); void error(int code); }
    static final String URL_FR = "https://alphacephei.com/vosk/models/vosk-model-small-fr-0.22.zip";
    static final int OFF = 0, WAKE = 1, CMD = 2;
    static final long QUIET = 7000, MAX = 15000;
    final Mic mic; final Out out; final Object lock = new Object();
    volatile long pause = 2000; volatile int want = OFF; volatile boolean ready, dead, micOn; long model, wakeRec, cmdRec; final List<String> calls = new ArrayList<String>();
    Ear(Mic m, Out o) { mic = m; out = o; }

    /** Charge le modèle (1 à 3 secondes) puis lance l'écoute. */
    synchronized boolean load(File dir, String[] names, String hello) {
        if (ready) return true;
        if (!Vosk.ok || !new File(dir, "ok").exists()) return false;
        model = Vosk.model(dir.getPath()); if (model == 0) return false;
        for (String n : names) { boolean all = true; for (String w : n.split(" ")) all &= Vosk.word(model, w) >= 0; if (all) calls.add(hello + " " + n); if (calls.size() == 3) break; }
        if (calls.isEmpty()) return false;
        StringBuilder g = new StringBuilder("[");
        for (String c : calls) g.append('"').append(c).append("\",");
        // des phrases proches, pour qu'elle ne se réveille pas pour rien
        for (String d : (hello + "," + hello + " moi," + hello + " donc," + hello + " lui,non,alors,bonjour,nord,encore,alors non").split(",")) { boolean all = true; for (String w : d.split(" ")) all &= Vosk.word(model, w) >= 0; if (all) g.append('"').append(d).append("\","); }
        wakeRec = Vosk.rec(model, g + "\"[unk]\"]"); cmdRec = Vosk.rec(model, null);
        ready = wakeRec != 0 && cmdRec != 0;
        if (ready) new Thread("nora-oreille") { public void run() { android_audio(); loop(); } }.start();
        return ready;
    }
    void android_audio() { Thread.currentThread().setPriority(Thread.MAX_PRIORITY - 1); }
    void set(int m) { synchronized (lock) { want = m; gen++; lock.notifyAll(); } }
    volatile int gen;
    void stop() { dead = true; set(OFF); }
    static String val(String json) { int a = json.indexOf(": \""), b = json.lastIndexOf('"'); return a < 0 || b <= a + 2 ? "" : json.substring(a + 3, b).trim(); }
    boolean called(String t) { for (String c : calls) if ((" " + t + " ").contains(" " + c + " ")) return true; return false; }

    void loop() {
        short[] b = new short[1600]; int g = -1, seen = 0; long t0 = 0, moved = 0; String last = "", kept = "";
        while (!dead) {
            int m;
            synchronized (lock) {
                m = want;
                if (m == OFF) { if (micOn) { mic.close(); micOn = false; lock.notifyAll(); } try { lock.wait(); } catch (InterruptedException e) {} continue; }
            }
            if (g != gen) { g = gen; seen = 0; last = ""; kept = ""; t0 = System.currentTimeMillis(); Vosk.reset(m == WAKE ? wakeRec : cmdRec); }
            if (!micOn) { if (mic.open()) micOn = true; else { try { Thread.sleep(700); } catch (InterruptedException e) {} continue; } }
            int n = mic.read(b); if (n <= 0) { mic.close(); micOn = false; continue; }
            if (g != gen) continue;
            if (m == WAKE) {
                boolean end = Vosk.feed(wakeRec, b, n) != 0; String t = val(end ? Vosk.result(wakeRec) : Vosk.partial(wakeRec));
                if (called(t)) { if (end || ++seen >= 2) { if (g == gen) { set(OFF); out.wake(); } } } else seen = 0;
            } else {
                boolean end = Vosk.feed(cmdRec, b, n) != 0; String t = val(end ? Vosk.result(cmdRec) : Vosk.partial(cmdRec)); long d = System.currentTimeMillis() - t0;
                String all = (kept + " " + t).trim();
                if (!t.isEmpty() && !all.equals(last)) { last = all; moved = System.currentTimeMillis(); out.partial(all); }
                if (end && !t.isEmpty()) kept = all; // petite pause : on garde et on continue d'écouter
                if (!last.isEmpty() && System.currentTimeMillis() - moved > pause) { set(OFF); out.text(last); }
                else if (last.isEmpty() ? d > QUIET : d > MAX) { set(OFF); if (last.isEmpty()) out.error(7); else out.text(last); }
            }
        }
        if (micOn) mic.close();
    }
    /** Attend que le micro soit libre (pour laisser la place à une autre écoute). */
    void freeMic() { synchronized (lock) { long end = System.currentTimeMillis() + 400; while (micOn && System.currentTimeMillis() < end) try { lock.wait(50); } catch (InterruptedException e) {} } }

    interface Progress { void pct(int p); }
    static void fetch(File dir, Progress p) throws IOException {
        File zip = new File(dir.getParentFile(), "fr.zip"), tmp = new File(dir.getParentFile(), "fr.tmp"); wipe(tmp);
        HttpURLConnection c = (HttpURLConnection) new URL(URL_FR).openConnection(); c.setConnectTimeout(15000); c.setReadTimeout(30000);
        if (c.getResponseCode() != 200) throw new IOException("code " + c.getResponseCode());
        long total = Math.max(1, c.getContentLength()), got = 0; int shown = -1; byte[] b = new byte[65536]; int n;
        InputStream in = c.getInputStream(); OutputStream o = new FileOutputStream(zip);
        while ((n = in.read(b)) > 0) { o.write(b, 0, n); got += n; int q = (int) (got * 95 / total); if (q != shown) p.pct(shown = Math.min(95, q)); }
        o.close(); in.close(); unzip(zip, tmp); zip.delete();
        if (!new File(tmp, "am/final.mdl").exists()) throw new IOException("modèle incomplet");
        new File(tmp, "ok").createNewFile(); wipe(dir); if (!tmp.renameTo(dir)) throw new IOException("copie"); p.pct(100);
    }
    static void unzip(File zip, File to) throws IOException {
        ZipInputStream z = new ZipInputStream(new BufferedInputStream(new FileInputStream(zip))); ZipEntry e; byte[] b = new byte[65536]; int n; String root = to.getCanonicalPath() + File.separator; to.mkdirs();
        while ((e = z.getNextEntry()) != null) {
            String name = e.getName(); int i = name.indexOf('/'); if (i < 0 || i == name.length() - 1) continue;
            File f = new File(to, name.substring(i + 1)); if (!(f.getCanonicalPath() + File.separator).startsWith(root)) throw new IOException("chemin");
            if (e.isDirectory()) { f.mkdirs(); continue; } f.getParentFile().mkdirs();
            OutputStream o = new FileOutputStream(f); while ((n = z.read(b)) > 0) o.write(b, 0, n); o.close();
        } z.close();
    }
    static void wipe(File f) { File[] l = f.listFiles(); if (l != null) for (File x : l) wipe(x); f.delete(); }
}
