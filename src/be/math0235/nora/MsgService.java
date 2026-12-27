package be.math0235.nora;

import android.app.*;
import android.content.*;
import android.os.Bundle;
import android.service.notification.*;
import java.util.*;
import org.json.*;

/** Lit les notifications de messages et utilise leur bouton "Répondre" (comme Android Auto). Rien n'est envoyé ailleurs. */
public class MsgService extends NotificationListenerService {
    static class Msg { String key, app, from, text; long time; Notification.Action reply; }
    static final LinkedHashMap<String, Msg> msgs = new LinkedHashMap<String, Msg>();
    static volatile MainActivity ui;
    static final Set<String> CHAT = new HashSet<String>(Arrays.asList("com.discord", "com.zhiliaoapp.musically",
        "com.ss.android.ugc.trill", "com.snapchat.android", "com.instagram.android", "com.whatsapp", "com.facebook.orca",
        "com.google.android.apps.messaging", "com.samsung.android.messaging", "org.telegram.messenger"));

    @Override public void onListenerConnected() {
        try { StatusBarNotification[] a = getActiveNotifications(); if (a != null) for (StatusBarNotification s : a) add(s, false); } catch (Exception e) {}
    }
    @Override public void onNotificationPosted(StatusBarNotification s) { try { add(s, true); } catch (Exception e) {} }
    @Override public void onNotificationRemoved(StatusBarNotification s) { synchronized (msgs) { msgs.remove(s.getKey()); } }

    void add(StatusBarNotification s, boolean fresh) {
        if (s.getPackageName().equals(getPackageName())) return;
        Notification n = s.getNotification();
        if ((n.flags & (Notification.FLAG_GROUP_SUMMARY | Notification.FLAG_ONGOING_EVENT)) != 0) return;
        Notification.Action r = replyOf(n);
        if (r == null && !CHAT.contains(s.getPackageName())) return;
        Bundle x = n.extras;
        CharSequence title = x.getCharSequence(Notification.EXTRA_TITLE), text = x.getCharSequence(Notification.EXTRA_TEXT);
        if (title == null || text == null) return;
        Msg m = new Msg();
        m.key = s.getKey(); m.from = title.toString(); m.text = text.toString(); m.time = s.getPostTime(); m.reply = r;
        try { m.app = getPackageManager().getApplicationLabel(getPackageManager().getApplicationInfo(s.getPackageName(), 0)).toString(); }
        catch (Exception e) { m.app = s.getPackageName(); }
        boolean changed;
        synchronized (msgs) {
            Msg old = msgs.remove(m.key);
            changed = old == null || !old.text.equals(m.text);
            msgs.put(m.key, m);
            while (msgs.size() > 40) msgs.remove(msgs.keySet().iterator().next());
        }
        MainActivity u = ui;
        if (fresh && changed && u != null) u.emit("message", json(m));
    }
    static boolean free(Notification.Action a) {
        if (a == null || a.getRemoteInputs() == null) return false;
        for (RemoteInput i : a.getRemoteInputs()) if (i.getAllowFreeFormInput()) return true;
        return false;
    }
    static Notification.Action replyOf(Notification n) {
        if (n.actions != null) for (Notification.Action a : n.actions) if (free(a)) return a;
        for (Notification.Action a : new Notification.WearableExtender(n).getActions()) if (free(a)) return a;
        return null;
    }
    static JSONObject json(Msg m) {
        JSONObject o = new JSONObject();
        try { o.put("key", m.key).put("app", m.app).put("from", m.from).put("text", m.text).put("time", m.time).put("canReply", m.reply != null); } catch (JSONException e) {}
        return o;
    }
    static String all() {
        JSONArray a = new JSONArray();
        synchronized (msgs) { for (Msg m : msgs.values()) a.put(json(m)); }
        return a.toString();
    }
    static boolean reply(Context c, String key, String text) {
        Msg m; synchronized (msgs) { m = msgs.get(key); }
        if (m == null || m.reply == null) return false;
        Intent i = new Intent(); Bundle b = new Bundle();
        for (RemoteInput r : m.reply.getRemoteInputs()) if (r.getAllowFreeFormInput()) b.putCharSequence(r.getResultKey(), text);
        RemoteInput.addResultsToIntent(m.reply.getRemoteInputs(), i, b);
        try { m.reply.actionIntent.send(c, 0, i); return true; } catch (PendingIntent.CanceledException e) { return false; }
    }
}
