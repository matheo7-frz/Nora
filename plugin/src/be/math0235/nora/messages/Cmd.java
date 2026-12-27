package be.math0235.nora.messages;
import android.content.*;
/** Ordres venant de Nora (même signature obligatoire) : réglages, réponse, liste des messages. */
public class Cmd extends BroadcastReceiver {
    @Override public void onReceive(Context c, Intent i) {
        String t = i.getStringExtra("t");
        if ("settings".equals(t)) {
            SharedPreferences.Editor e = c.getSharedPreferences("n", 0).edit();
            for (String k : new String[]{"readMsgs", "readCalls", "skipApps", "dnd", "rate", "voice"}) if (i.hasExtra(k)) e.putString(k, i.getStringExtra(k));
            e.apply();
        } else if (Listener.me != null) {
            if ("reply".equals(t)) setResultCode(Listener.me.reply(i.getStringExtra("key"), i.getStringExtra("text")) ? 1 : 2);
            else if ("sync".equals(t)) Listener.me.sync();
        }
    }
}
