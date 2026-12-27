package be.math0235.nora.messages;
import java.text.Normalizer;
import java.util.*;
/** Transforme une notification en phrase à dire. Sans Android, pour pouvoir le tester. */
final class Say {
    static String flat(String s) { return Normalizer.normalize(s == null ? "" : s, Normalizer.Form.NFD).replaceAll("\\p{M}", "").toLowerCase(Locale.ROOT); }
    static String clean(String s) {
        s = (s == null ? "" : s).replaceAll("https?://\\S+", " un lien ").replaceAll("[\\x{1F000}-\\x{1FAFF}\\x{2600}-\\x{27BF}\\x{FE0F}\\x{200D}\\x{20E3}\\x{E0020}-\\x{E007F}]", " ").replaceAll("\\s+", " ").trim();
        return s.length() > 300 ? s.substring(0, 300) + ", et la suite." : s;
    }
    static boolean code(String t) { String f = flat(t); return f.matches("(?s).*(?<!\\d)(\\d{4,8}|\\d{3}[ -]\\d{3})(?!\\d).*") && f.matches("(?s).*\\b(code|otp|verification|authentification|itsme|bancontact)\\b.*"); }
    static boolean skip(String app, String pkg, String list) {
        for (String x : (list == null ? "discord" : list).split(",")) { x = flat(x).replaceAll("[^a-z0-9]", ""); if (x.length() > 1 && (flat(app).replaceAll("[^a-z0-9]", "").contains(x) || pkg.toLowerCase(Locale.ROOT).contains(x))) return true; }
        return false;
    }
    static String message(String app, String from, String group, String text) {
        from = clean(from); group = clean(group); String who = group.isEmpty() || group.equals(from) ? "Message de " + (from.isEmpty() ? "quelqu'un" : from) : (from.isEmpty() ? "Message" : from) + ", dans le groupe " + group;
        String t = clean(text);
        if (code(text)) return who + ", sur " + app + ". C'est un code, je ne le dis pas à voix haute.";
        return who + ", sur " + app + (t.isEmpty() ? ". Il y a un emoji ou une image." : " : " + t);
    }
    static String call(String app, String name, String group, String text, boolean phone) {
        name = clean(name); group = clean(group); boolean g = !group.isEmpty() || flat(text + " " + name).contains("groupe") || flat(text).contains("group");
        String n = group.isEmpty() ? name : group; if (n.isEmpty()) n = "un numéro inconnu"; if (n.matches("[+\\d ().-]{6,}")) n = "un numéro que tu n'as pas enregistré";
        return (g ? "Le groupe " + n.replaceAll("(?i)^(le )?groupe ", "") + " t'appelle" : n + " t'appelle") + (phone ? "." : ", sur " + app + ".");
    }
}
