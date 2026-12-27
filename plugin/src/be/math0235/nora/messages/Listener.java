package be.math0235.nora.messages;
import android.app.*;
import android.content.*;
import android.media.AudioManager;
import android.os.*;
import android.service.notification.*;
import android.speech.tts.TextToSpeech;
import java.util.*;
/** Lit les notifications de messages et d'appels. Tout reste dans le téléphone. */
public class Listener extends NotificationListenerService {
    static volatile Listener me;
    static final String P = "be.math0235.nora.LINK";
    static class Msg { String key, app, pkg, from, group, text; long time; Notification.Action reply; }
    final LinkedHashMap<String, Msg> msgs = new LinkedHashMap<String, Msg>(); final Map<String, Long> calls = new HashMap<String, Long>(); final LinkedHashMap<String, Long> said = new LinkedHashMap<String, Long>();
    final Handler h = new Handler(Looper.getMainLooper()); TextToSpeech tts; boolean ttsOk;
    static final Set<String> CHAT = new HashSet<String>(Arrays.asList("com.zhiliaoapp.musically", "com.ss.android.ugc.trill", "com.snapchat.android", "com.instagram.android", "com.whatsapp", "com.facebook.orca", "com.google.android.apps.messaging", "com.samsung.android.messaging", "com.android.mms", "org.telegram.messenger", "com.discord"));

    SharedPreferences sp() { return getSharedPreferences("n", 0); }
    @Override public void onListenerConnected() { me = this; if (tts == null) tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() { public void onInit(int s) { ttsOk = s == 0; if (ttsOk) tts.setLanguage(Locale.FRANCE); } });
        try { for (StatusBarNotification s : getActiveNotifications()) seen(s, false); } catch (Exception e) {} sync(); }
    @Override public void onDestroy() { me = null; if (tts != null) tts.shutdown(); super.onDestroy(); }
    @Override public void onNotificationPosted(StatusBarNotification s) { try { seen(s, true); } catch (Exception e) {} }
    @Override public void onNotificationRemoved(StatusBarNotification s) { calls.remove(s.getKey()); if (msgs.remove(s.getKey()) != null) send(new Intent().putExtra("t", "gone").putExtra("key", s.getKey()), null); }

    static String str(Bundle b, String k) { CharSequence c = b.getCharSequence(k); return c == null ? "" : c.toString(); }
    void seen(StatusBarNotification s, boolean fresh) {
        String pkg = s.getPackageName(); if (pkg.startsWith("be.math0235.nora")) return;
        Notification n = s.getNotification(); Bundle x = n.extras; String title = str(x, Notification.EXTRA_TITLE), text = str(x, Notification.EXTRA_TEXT), group = str(x, "android.conversationTitle"), app = pkg;
        try { app = getPackageManager().getApplicationLabel(getPackageManager().getApplicationInfo(pkg, 0)).toString(); } catch (Exception e) {}
        if (Notification.CATEGORY_CALL.equals(n.category)) { if (fresh && incoming(n)) call(s.getKey(), app, pkg, title, group, text); return; }
        if ((n.flags & (Notification.FLAG_GROUP_SUMMARY | Notification.FLAG_ONGOING_EVENT)) != 0) return;
        Notification.Action r = replyOf(n);
        if (r == null && !CHAT.contains(pkg) && !Notification.CATEGORY_MESSAGE.equals(n.category)) return;
        Parcelable[] ps = x.getParcelableArray("android.messages"); long when = s.getPostTime();
        if (ps != null && ps.length > 0 && ps[ps.length - 1] instanceof Bundle) { // conversation : on prend le dernier message
            Bundle l = (Bundle) ps[ps.length - 1]; String t = str(l, "text"), w = str(l, "sender"); if (!t.isEmpty()) text = t; when = l.getLong("time", when);
            if (!w.isEmpty() && !group.isEmpty()) title = w; else if (w.isEmpty() && l.containsKey("sender") == false && l.get("sender_person") == null && ps.length > 1) return; // c'est ta propre réponse
        }
        if (title.isEmpty() && text.isEmpty()) return;
        Msg m = new Msg(); m.key = s.getKey(); m.app = pkg.contains("messaging") || pkg.contains(".mms") ? "SMS" : app; m.pkg = pkg; m.from = title; m.group = group; m.text = text; m.time = when; m.reply = r;
        msgs.remove(m.key); msgs.put(m.key, m); while (msgs.size() > 40) msgs.remove(msgs.keySet().iterator().next());
        String id = pkg + "|" + title + "|" + text; Long was = said.remove(id); long now = SystemClock.elapsedRealtime(); said.put(id, now); while (said.size() > 80) said.remove(said.keySet().iterator().next());
        boolean speak = fresh && (was == null || now - was > 60000) && on("readMsgs") && !Say.skip(app, pkg, sp().getString("skipApps", "discord"));
        send(ev(m), speak ? Say.message(m.app, m.from, m.group, m.text) : null);
    }
    boolean on(String k) { return !"0".equals(sp().getString(k, "1")) && !("1".equals(sp().getString("dnd", "0")) && getCurrentInterruptionFilter() > INTERRUPTION_FILTER_ALL); }
    static boolean incoming(Notification n) {
        int t = n.extras.getInt("android.callType", 0); if (t > 0) return t == 1; if (n.fullScreenIntent != null) return true;
        if (n.actions != null) for (Notification.Action a : n.actions) if (a.title != null && Say.flat(a.title.toString()).matches(".*(repondre|accepter|decrocher|answer|accept|rejoindre).*")) return true;
        return false;
    }
    void call(final String key, String app, String pkg, String name, String group, String text) {
        if (calls.containsKey(key) || !on("readCalls")) return; calls.put(key, 1L);
        boolean phone = pkg.contains("dialer") || pkg.contains("telecom") || pkg.contains("incallui") || pkg.contains("contacts") || pkg.equals("com.android.phone");
        final String t = Say.call(app, name, group, text, phone); final int[] n = {0};
        h.post(new Runnable() { public void run() { if (!calls.containsKey(key)) return; send(new Intent().putExtra("t", "call"), t); if (++n[0] < 3) h.postDelayed(this, 7000); } });
    }
    Intent ev(Msg m) { return new Intent().putExtra("t", "msg").putExtra("key", m.key).putExtra("app", m.app).putExtra("from", m.from).putExtra("group", m.group).putExtra("text", m.text).putExtra("time", m.time).putExtra("canReply", m.reply != null); }
    void sync() { for (Msg m : msgs.values()) send(ev(m), null); }
    /** Nora parle si elle est ouverte ; sinon c'est ce module qui parle. */
    void send(Intent i, final String say) {
        i.setAction("be.math0235.nora.EVENT").setPackage("be.math0235.nora"); if (say != null) i.putExtra("say", say);
        sendOrderedBroadcast(i, P, new BroadcastReceiver() { public void onReceive(Context c, Intent x) { if (say != null && getResultCode() != 1) speak(say); } }, h, 0, null, null);
    }
    void speak(String t) {
        if (!ttsOk) return; try { tts.setSpeechRate(Float.parseFloat(sp().getString("rate", "1"))); String v = sp().getString("voice", ""); if (!v.isEmpty()) for (android.speech.tts.Voice w : tts.getVoices()) if (w.getName().equals(v)) tts.setVoice(w); } catch (Exception e) {}
        ((AudioManager) getSystemService(AUDIO_SERVICE)).requestAudioFocus(null, AudioManager.STREAM_MUSIC, AudioManager.AUDIOFOCUS_GAIN_TRANSIENT_MAY_DUCK);
        tts.speak(t, TextToSpeech.QUEUE_ADD, null, "n"); h.postDelayed(new Runnable() { public void run() { ((AudioManager) getSystemService(AUDIO_SERVICE)).abandonAudioFocus(null); } }, 3000 + t.length() * 80);
    }
    static boolean free(Notification.Action a) { if (a == null || a.getRemoteInputs() == null) return false; for (RemoteInput i : a.getRemoteInputs()) if (i.getAllowFreeFormInput()) return true; return false; }
    static Notification.Action replyOf(Notification n) {
        if (n.actions != null) for (Notification.Action a : n.actions) if (free(a)) return a;
        for (Notification.Action a : new Notification.WearableExtender(n).getActions()) if (free(a)) return a; return null;
    }
    boolean reply(String key, String text) {
        Msg m = msgs.get(key); if (m == null || m.reply == null) return false; Intent i = new Intent(); Bundle b = new Bundle();
        for (RemoteInput r : m.reply.getRemoteInputs()) if (r.getAllowFreeFormInput()) b.putCharSequence(r.getResultKey(), text);
        RemoteInput.addResultsToIntent(m.reply.getRemoteInputs(), i, b);
        try { m.reply.actionIntent.send(this, 0, i); return true; } catch (PendingIntent.CanceledException e) { return false; }
    }
}
