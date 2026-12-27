package be.math0235.nora;

import java.net.*;
import java.nio.charset.Charset;
import java.util.*;

/** Réveille une PlayStation en mode repos, sur le wifi de la maison (même protocole que PS Remote Play). */
final class Play {
    static final Charset U = Charset.forName("UTF-8");
    static String search(boolean ps5) { return "SRCH * HTTP/1.1\ndevice-discovery-protocol-version:" + (ps5 ? "00030010" : "00020020") + "\n"; }
    static String wake(boolean ps5, String key) { return "WAKEUP * HTTP/1.1\nclient-type:vr\nauth-type:R\nmodel:w\napp-type:r\nuser-credential:" + Long.toString(Long.parseLong(key, 16)) + "\ndevice-discovery-protocol-version:" + (ps5 ? "00030010" : "00020020") + "\n"; }
    static int code(String reply) { String[] p = reply.split("\\s+", 3); try { return p[0].startsWith("HTTP/") ? Integer.parseInt(p[1]) : 0; } catch (Exception e) { return 0; } }
    /** "on" : déjà allumée, "woke" : elle s'est allumée, "sent" : réveil envoyé sans confirmation, "none" : introuvable. */
    static String run(boolean ps5, String key, Collection<InetAddress> to, int port, int seconds) throws Exception {
        DatagramSocket s = null; for (int p = 9303; p < 9320 && s == null; p++) try { s = new DatagramSocket(p); } catch (SocketException e) {} if (s == null) s = new DatagramSocket();
        try {
            s.setBroadcast(true); s.setSoTimeout(250); Set<InetAddress> dst = new LinkedHashSet<InetAddress>(to); InetAddress found = null; int first = 0; long end = System.currentTimeMillis() + seconds * 1000L; byte[] b = new byte[2048];
            for (int n = 0; System.currentTimeMillis() < end; n++) {
                send(s, search(ps5), dst, port); if (first != 200 && n > 0) { send(s, wake(ps5, key), dst, port); }
                long next = System.currentTimeMillis() + 1000;
                while (System.currentTimeMillis() < next) { DatagramPacket p = new DatagramPacket(b, b.length); try { s.receive(p); } catch (SocketTimeoutException e) { continue; }
                    int c = code(new String(b, 0, p.getLength(), U)); if (c != 200 && c != 620) continue; found = p.getAddress(); dst.add(found);
                    if (first == 0) first = c; if (c == 200) return first == 200 && n < 2 ? "on" : "woke"; }
                if (found == null && n >= 9) return "none";
            }
            return found == null ? "none" : "sent";
        } finally { s.close(); }
    }
    static void send(DatagramSocket s, String m, Collection<InetAddress> to, int port) { byte[] d = m.getBytes(U); for (InetAddress a : to) try { s.send(new DatagramPacket(d, d.length, a, port)); } catch (Exception e) {} }
}
