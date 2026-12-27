package be.math0235.nora;

import java.io.*;
import java.net.*;
import java.nio.charset.Charset;
import java.security.*;
import java.util.*;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

/** Lien chiffré entre le téléphone et Nora sur PC, sur le wifi de la maison. Rien ne passe par internet. */
public class Link {
    public interface Host { String key(); void saveKey(String hex); void state(boolean on, String pc); void message(String json); }
    static final int PORT = 47630, FIND = 47631;
    static final Charset U = Charset.forName("UTF-8");
    static final String ABC = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";
    final Host host; final SecureRandom rnd = new SecureRandom();
    volatile boolean run = true; volatile String code; volatile Conn live; int bad;
    ServerSocket srv; DatagramSocket udp;
    Link(Host h) { host = h; }

    void start() {
        new Thread("nora-link") { public void run() { while (run) { try {
            srv = new ServerSocket(); srv.setReuseAddress(true); srv.bind(new InetSocketAddress(PORT));
            while (run) { final Socket s = srv.accept(); new Thread("nora-pc") { public void run() { new Conn(s).serve(); } }.start(); }
        } catch (IOException e) { close(srv); nap(3000); } } } }.start();
        new Thread("nora-find") { public void run() { while (run) { try {
            udp = new DatagramSocket(null); udp.setReuseAddress(true); udp.bind(new InetSocketAddress(FIND)); byte[] b = new byte[64];
            while (run) { DatagramPacket p = new DatagramPacket(b, 64); udp.receive(p);
                if (new String(b, 0, p.getLength(), U).equals("NORA?")) { byte[] r = "NORA!".getBytes(U); udp.send(new DatagramPacket(r, r.length, p.getSocketAddress())); } }
        } catch (IOException e) { if (udp != null) udp.close(); nap(3000); } } } }.start();
    }
    void stop() { run = false; close(srv); if (udp != null) udp.close(); Conn c = live; if (c != null) close(c.s); }
    static void close(Closeable c) { try { if (c != null) c.close(); } catch (IOException e) {} }
    static void nap(long ms) { try { Thread.sleep(ms); } catch (InterruptedException e) {} }
    synchronized String open() { StringBuilder s = new StringBuilder(); for (int i = 0; i < 8; i++) s.append(ABC.charAt(rnd.nextInt(ABC.length()))); bad = 0; return code = s.toString(); }
    void forget() { host.saveKey(""); Conn c = live; if (c != null) close(c.s); }
    boolean send(String json) { Conn c = live; return c != null && c.write(json); }

    static byte[] hmac(byte[] k, byte[]... d) { try { Mac m = Mac.getInstance("HmacSHA256"); m.init(new SecretKeySpec(k, "HmacSHA256")); for (byte[] x : d) m.update(x); return m.doFinal(); } catch (GeneralSecurityException e) { throw new RuntimeException(e); } }
    static byte[] pbkdf2(String pw, byte[] salt, int n) { try {
        Mac m = Mac.getInstance("HmacSHA256"); m.init(new SecretKeySpec(pw.getBytes(U), "HmacSHA256")); m.update(salt); byte[] u = m.doFinal(new byte[]{0, 0, 0, 1}), t = u.clone();
        for (int i = 1; i < n; i++) { u = m.doFinal(u); for (int j = 0; j < 32; j++) t[j] ^= u[j]; } return t;
    } catch (GeneralSecurityException e) { throw new RuntimeException(e); } }
    static String hex(byte[] b) { StringBuilder s = new StringBuilder(); for (byte x : b) s.append(String.format("%02x", x & 255)); return s.toString(); }
    static byte[] unhex(String s) { byte[] b = new byte[s.length() / 2]; for (int i = 0; i < b.length; i++) b[i] = (byte) Integer.parseInt(s.substring(2 * i, 2 * i + 2), 16); return b; }
    static byte[] num(long c) { byte[] b = new byte[8]; for (int i = 7; i >= 0; i--) { b[i] = (byte) c; c >>= 8; } return b; }
    static byte[] mix(byte[] k, long c, byte[] d) { byte[] o = d.clone(), n = num(c); for (int i = 0; i < d.length; i += 32) { byte[] ks = hmac(k, n, num(i / 32)); for (int j = 0; j < 32 && i + j < d.length; j++) o[i + j] ^= ks[j]; } return o; }

    class Conn {
        final Socket s; InputStream in; OutputStream out; byte[] oe, om, ie, im; long oc, ic; String pc = "PC";
        Conn(Socket s) { this.s = s; }
        String line() throws IOException { ByteArrayOutputStream b = new ByteArrayOutputStream(); int c; while ((c = in.read()) != '\n') { if (c < 0 || b.size() > 200000) throw new EOFException(); b.write(c); } return b.toString("UTF-8"); }
        void raw(String t) throws IOException { out.write((t + "\n").getBytes(U)); out.flush(); }
        synchronized boolean write(String j) { try { byte[] ct = mix(oe, oc, j.getBytes(U)); raw(hex(ct) + " " + hex(hmac(om, num(oc), ct))); oc++; return true; } catch (IOException e) { close(s); return false; } }
        String read() throws IOException { String[] p = line().split(" "); byte[] ct = unhex(p[0]); if (p.length != 2 || !MessageDigest.isEqual(hmac(im, num(ic), ct), unhex(p[1]))) throw new IOException("sceau"); return new String(mix(ie, ic++, ct), U); }
        void serve() {
            boolean on = false;
            try {
                s.setSoTimeout(10000); s.setTcpNoDelay(true); in = new BufferedInputStream(s.getInputStream()); out = s.getOutputStream();
                byte[] salt = new byte[16]; rnd.nextBytes(salt); raw("NORA1 " + hex(salt));
                String[] a = line().split(" "); if (a.length != 3) return;
                boolean pair = a[0].equals("pair"); byte[] nonce = unhex(a[1]), base; String c = code, k = host.key();
                if (pair) { if (c == null) { raw("ferme"); return; } base = pbkdf2(c, salt, 60000); } else { if (k.length() != 64) { raw("non"); return; } base = unhex(k); }
                byte[] m = hmac(base, salt, nonce);
                if (!MessageDigest.isEqual(hmac(m, "pc".getBytes(U)), unhex(a[2]))) { if (pair) synchronized (Link.this) { if (++bad >= 5) code = null; } raw("non"); return; }
                raw("ok " + hex(hmac(m, "tel".getBytes(U))));
                oe = hmac(m, "te".getBytes(U)); om = hmac(m, "tm".getBytes(U)); ie = hmac(m, "pe".getBytes(U)); im = hmac(m, "pm".getBytes(U));
                String hello = read(); if (hello.length() < 60) pc = hello;
                if (pair) { byte[] nk = new byte[32]; rnd.nextBytes(nk); if (!write("key " + hex(nk))) return; if (!read().equals("saved")) return; host.saveKey(hex(nk)); code = null; }
                Conn old = live; live = this; on = true; if (old != null) close(old.s);
                s.setSoTimeout(40000); host.state(true, pc);
                while (run) { String j = read(); if (j.equals("ping")) write("pong"); else host.message(j); }
            } catch (Exception e) {
            } finally { close(s); if (on && live == this) { live = null; host.state(false, pc); } }
        }
    }
}
