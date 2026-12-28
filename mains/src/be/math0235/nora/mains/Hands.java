package be.math0235.nora.mains;
import android.accessibilityservice.AccessibilityService;
import android.os.*;
import android.view.accessibility.*;
import java.util.*;
/** Les mains de Nora : appuie sur un bouton quand tu le demandes. Ne garde et n'envoie rien de ce qui est à l'écran. */
public class Hands extends AccessibilityService {
    interface Done { void done(int code); }   // 1 fait, 2 pas trouvé, 3 interdit, 5 pas activé
    static volatile Hands me; final Handler h = new Handler(Looper.getMainLooper());
    @Override protected void onServiceConnected() { me = this; }
    @Override public void onDestroy() { me = null; super.onDestroy(); }
    @Override public boolean onUnbind(android.content.Intent i) { me = null; return super.onUnbind(i); }
    @Override public void onAccessibilityEvent(AccessibilityEvent e) {}
    @Override public void onInterrupt() {}
    void run(final String t, final String q, final Done d) { h.post(new Runnable() { public void run() {
        try {
            if ("back".equals(t)) { d.done(performGlobalAction(GLOBAL_ACTION_BACK) ? 1 : 2); return; }
            if ("home".equals(t)) { d.done(performGlobalAction(GLOBAL_ACTION_HOME) ? 1 : 2); return; }
            if ("whatsapp".equals(t)) { whatsapp(d, 0); return; }
            if ("halt".equals(t)) { turn++; d.done(1); return; }
            if ("notifs".equals(t) || "quick".equals(t)) { d.done(performGlobalAction("quick".equals(t) ? GLOBAL_ACTION_QUICK_SETTINGS : GLOBAL_ACTION_NOTIFICATIONS) ? 1 : 2); return; }
            if ("addsnap".equals(t)) { addSnap(d, 0); return; }
            if ("chat".equals(t)) { org.json.JSONObject o = new org.json.JSONObject(q); chat(d, o.getString("pkg"), o.getString("open"), o.getString("text"), Safe.flat(o.optString("who")), 0, false); return; }
            if ("recents".equals(t)) { d.done(performGlobalAction(GLOBAL_ACTION_RECENTS) ? 1 : 2); return; }
            if ("lock".equals(t) || "shot".equals(t)) { d.done(Build.VERSION.SDK_INT >= 28 && performGlobalAction("lock".equals(t) ? 8 : 9) ? 1 : 2); return; }
            AccessibilityNodeInfo r = getRootInActiveWindow(); if (r == null) { d.done(2); return; }
            if (!Safe.app(String.valueOf(r.getPackageName()))) { d.done(3); return; }
            if ("down".equals(t) || "up".equals(t)) { d.done(scroll(r, "down".equals(t)) ? 1 : 2); return; }
            if ("swipe".equals(t)) { String[] a = q.split(","); int wait = Integer.parseInt(a[1]); boolean ok = scroll(r, true); if (ok) swipe(++turn, Math.min(50, Integer.parseInt(a[0])) - 1, wait > 0 ? wait * 1000 : 1400, String.valueOf(r.getPackageName())); d.done(ok ? 1 : 2); return; }
            if (Safe.WORDS.containsKey(t)) { AccessibilityNodeInfo[] b = {null}; boolean done = know(r, t, b); d.done(b[0] != null && click(b[0]) ? 1 : done ? 6 : 2); return; }
            if (!"press".equals(t) || !Safe.label(q)) { d.done(3); return; }
            AccessibilityNodeInfo n = find(r, Safe.flat(q)); if (n == null) { d.done(2); return; }
            if (!Safe.label(text(n))) { d.done(3); return; }
            d.done(click(n) ? 1 : 2);
        } catch (Exception e) { d.done(2); }
    } }); }
    int turn = 0;
    /** Défile encore n fois. S'arrête si tu dis stop ou si tu changes d'appli. */
    void swipe(final int my, final int n, final int wait, final String pkg) { if (n > 0) h.postDelayed(new Runnable() { public void run() { try { AccessibilityNodeInfo r = getRootInActiveWindow(); if (my != turn || r == null || !pkg.contentEquals(String.valueOf(r.getPackageName())) || !scroll(r, true)) return; swipe(my, n - 1, wait, pkg); } catch (Exception e) {} } }, wait); }
    /** Cherche J'aime, Suivre, Commentaires… Répond vrai si c'est déjà fait. */
    static boolean know(AccessibilityNodeInfo r, String t, AccessibilityNodeInfo[] out) {
        ArrayDeque<AccessibilityNodeInfo> l = new ArrayDeque<AccessibilityNodeInfo>(); l.add(r); int seen = 0, top = 0; boolean done = false;
        while (!l.isEmpty() && seen++ < 4000) { AccessibilityNodeInfo n = l.poll();
            if (n.isVisibleToUser() && !n.isEditable()) { int s = Math.max(Safe.know(t, text(n)), Safe.know(t, Safe.flat(n.getContentDescription()))); if (s > 0 && (n.isSelected() || n.isChecked()) && !"comments".equals(t) && !"play".equals(t)) s = -1; if (s < 0) done = true; else if (s > top && target(n) != null) { top = s; out[0] = n; } }
            for (int i = 0; i < n.getChildCount(); i++) { AccessibilityNodeInfo c = n.getChild(i); if (c != null) l.add(c); } }
        if (done) out[0] = null; return done;
    }
    static String text(AccessibilityNodeInfo n) { if (n.isPassword()) return ""; String t = Safe.flat(n.getText()); return t.isEmpty() ? Safe.flat(n.getContentDescription()) : t; }
    static AccessibilityNodeInfo find(AccessibilityNodeInfo r, String want) {
        ArrayDeque<AccessibilityNodeInfo> l = new ArrayDeque<AccessibilityNodeInfo>(); l.add(r); AccessibilityNodeInfo best = null; int top = 0, seen = 0;
        while (!l.isEmpty() && seen++ < 4000) {
            AccessibilityNodeInfo n = l.poll(); if (n == null) continue;
            if (n.isVisibleToUser() && n.isEnabled() && !n.isEditable()) { int s = Math.max(Safe.score(want, text(n)), n.isPassword() ? 0 : Safe.score(want, Safe.flat(n.getContentDescription()))) * 2 + (n.isClickable() ? 1 : 0); if (s > 1 && s > top && target(n) != null) { best = n; top = s; } }
            for (int i = 0; i < n.getChildCount(); i++) { AccessibilityNodeInfo c = n.getChild(i); if (c != null) l.add(c); }
        }
        return best;
    }
    static AccessibilityNodeInfo target(AccessibilityNodeInfo n) { for (int k = 0; n != null && k < 5; k++, n = n.getParent()) if (n.isClickable()) return n; return null; }
    static boolean click(AccessibilityNodeInfo n) { AccessibilityNodeInfo t = target(n); return t != null && t.performAction(AccessibilityNodeInfo.ACTION_CLICK); }
    static boolean scroll(AccessibilityNodeInfo r, boolean down) {
        ArrayDeque<AccessibilityNodeInfo> l = new ArrayDeque<AccessibilityNodeInfo>(); l.add(r); int seen = 0;
        while (!l.isEmpty() && seen++ < 4000) { AccessibilityNodeInfo n = l.poll(); if (n.isScrollable() && n.isVisibleToUser() && n.performAction(down ? AccessibilityNodeInfo.ACTION_SCROLL_FORWARD : AccessibilityNodeInfo.ACTION_SCROLL_BACKWARD)) return true; for (int i = 0; i < n.getChildCount(); i++) { AccessibilityNodeInfo c = n.getChild(i); if (c != null) l.add(c); } }
        return false;
    }
    static final Set<String> CHATS = new HashSet<String>(Arrays.asList("com.snapchat.android", "com.instagram.android", "com.facebook.orca", "com.zhiliaoapp.musically", "org.telegram.messenger", "com.discord"));
    static final int IME_ENTER = 16908372;   // accessibilityActionImeEnter, Android 11 et plus
    /** La conversation est ouverte par un lien avec le pseudo exact : touche « Message » si besoin, écrit, puis envoie. */
    void chat(final Done d, final String pkg, final String open, final String text, final String who, final int n, final boolean opened) {
        if (!CHATS.contains(pkg)) { d.done(3); return; } boolean now = opened;
        try {
            AccessibilityNodeInfo r = getRootInActiveWindow();
            if (r != null && n > 1 && pkg.contentEquals(String.valueOf(r.getPackageName()))) {
                // sans pseudo : on touche la personne dans la liste, et on n'écrit que si son nom est en haut de la conversation
                if (!who.isEmpty() && !opened) {
                    int[] many = {0}; AccessibilityNodeInfo p = named(r, who, many); if (many[0] > 1) { d.done(8); return; }
                    if (p != null && click(p)) now = true; else if (n % 4 == 2) for (String o : open.split("\\|")) { AccessibilityNodeInfo b = exact(r, o); if (b != null && click(b)) break; }
                }
                final AccessibilityNodeInfo box = !who.isEmpty() && (!opened || named(r, who, new int[1]) == null) ? null : box(r);
                if (box != null) {
                    Bundle b = new Bundle(); b.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE, text); box.performAction(AccessibilityNodeInfo.ACTION_FOCUS);
                    if (!box.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, b)) { d.done(2); return; }
                    h.postDelayed(new Runnable() { public void run() { push(d, pkg, text, 0); } }, 700); return;
                }
                if (!opened && who.isEmpty()) for (String o : open.split("\\|")) { AccessibilityNodeInfo b = exact(r, o); if (b != null && click(b)) { now = true; break; } }
            }
        } catch (Exception e) {}
        final boolean was = now; if (n > 18) { d.done(2); return; } h.postDelayed(new Runnable() { public void run() { chat(d, pkg, open, text, who, n + 1, was); } }, 600);
    }
    /** Attend le profil Snapchat que Nora vient d'ouvrir et touche Ajouter, une seule fois. */
    void addSnap(final Done d, final int n) {
        try { AccessibilityNodeInfo r = getRootInActiveWindow();
            if (r != null && n > 1 && "com.snapchat.android".contentEquals(String.valueOf(r.getPackageName()))) {
                for (String o : new String[]{"ajouter", "ajouter un ami", "ajouter comme ami", "accepter", "add", "add friend", "accept"}) { AccessibilityNodeInfo b = exact(r, o); if (b != null && click(b)) { d.done(1); return; } }
                if (n > 4) for (String o : new String[]{"ajoute", "ajoutee", "added", "discuter", "chat"}) if (exact(r, o) != null) { d.done(6); return; }
            } } catch (Exception e) {}
        if (n > 16) { d.done(2); return; } h.postDelayed(new Runnable() { public void run() { addSnap(d, n + 1); } }, 600);
    }
    void push(final Done d, final String pkg, final String text, final int n) {
        try {
            AccessibilityNodeInfo r = getRootInActiveWindow(); if (r == null || !pkg.contentEquals(String.valueOf(r.getPackageName()))) { d.done(7); return; }
            for (String o : new String[]{"envoyer", "send", "envoyer le message", "send message", "envoyer un message"}) { AccessibilityNodeInfo b = exact(r, o); if (b != null && click(b)) { d.done(1); return; } }
            AccessibilityNodeInfo box = box(r); if (n > 0 && box != null && Build.VERSION.SDK_INT >= 30 && box.performAction(IME_ENTER)) { d.done(1); return; }
        } catch (Exception e) {}
        if (n > 2) { d.done(7); return; } h.postDelayed(new Runnable() { public void run() { push(d, pkg, text, n + 1); } }, 500);
    }
    /** La zone du message, jamais une recherche, un commentaire ou un mot de passe. */
    static AccessibilityNodeInfo box(AccessibilityNodeInfo r) {
        ArrayDeque<AccessibilityNodeInfo> l = new ArrayDeque<AccessibilityNodeInfo>(); l.add(r); int seen = 0; AccessibilityNodeInfo found = null;
        while (!l.isEmpty() && seen++ < 4000) { AccessibilityNodeInfo n = l.poll();
            if (n.isEditable() && n.isVisibleToUser() && !n.isPassword()) { String t = Safe.flat(n.getText()) + " " + Safe.flat(n.getContentDescription()) + " " + n.getViewIdResourceName(); if (!t.toLowerCase(Locale.ROOT).matches(".*(recherch|search|comment|legende|caption).*")) found = n; }
            for (int i = 0; i < n.getChildCount(); i++) { AccessibilityNodeInfo c = n.getChild(i); if (c != null) l.add(c); } }
        return found;
    }
    /** La personne : nom exact d'abord, sinon le seul nom qui commence pareil. many : combien de noms différents. */
    static AccessibilityNodeInfo named(AccessibilityNodeInfo r, String who, int[] many) {
        ArrayDeque<AccessibilityNodeInfo> l = new ArrayDeque<AccessibilityNodeInfo>(); l.add(r); int seen = 0; AccessibilityNodeInfo near = null; Set<String> names = new HashSet<String>();
        while (!l.isEmpty() && seen++ < 4000) { AccessibilityNodeInfo n = l.poll();
            if (n.isVisibleToUser() && !n.isEditable() && target(n) != null) { String t = Safe.flat(n.getText()); if (t.isEmpty()) t = ""; if (t.equals(who)) { many[0] = 1; return n; } if (t.length() < 40 && t.startsWith(who + " ")) { names.add(t); near = n; } }
            for (int i = 0; i < n.getChildCount(); i++) { AccessibilityNodeInfo c = n.getChild(i); if (c != null) l.add(c); } }
        many[0] = names.size(); return near;
    }
    static AccessibilityNodeInfo exact(AccessibilityNodeInfo r, String want) {
        ArrayDeque<AccessibilityNodeInfo> l = new ArrayDeque<AccessibilityNodeInfo>(); l.add(r); int seen = 0;
        while (!l.isEmpty() && seen++ < 4000) { AccessibilityNodeInfo n = l.poll(); if (n.isVisibleToUser() && n.isEnabled() && !n.isEditable() && (want.equals(Safe.flat(n.getText())) || want.equals(Safe.flat(n.getContentDescription()))) && target(n) != null) return n; for (int i = 0; i < n.getChildCount(); i++) { AccessibilityNodeInfo c = n.getChild(i); if (c != null) l.add(c); } }
        return null;
    }
    /** Attend la conversation que Nora vient d'ouvrir, puis touche Envoyer. Seulement dans WhatsApp. */
    void whatsapp(final Done d, final int n) {
        AccessibilityNodeInfo r = getRootInActiveWindow();
        if (r != null && "com.whatsapp".contentEquals(String.valueOf(r.getPackageName()))) { List<AccessibilityNodeInfo> l = r.findAccessibilityNodeInfosByViewId("com.whatsapp:id/send"); if (l != null) for (AccessibilityNodeInfo b : l) if (b.isVisibleToUser() && click(b)) { d.done(1); return; } }
        if (n > 13) { d.done(2); return; } h.postDelayed(new Runnable() { public void run() { whatsapp(d, n + 1); } }, 600);
    }
}
