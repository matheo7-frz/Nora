package be.math0235.nora.mains;
import android.content.*;
/** Ordres venant de Nora seulement (même signature obligatoire). */
public class Cmd extends BroadcastReceiver {
    @Override public void onReceive(Context c, Intent i) {
        final Hands h = Hands.me; if (h == null) { setResultCode(5); return; }
        final PendingResult p = goAsync(); h.run(i.getStringExtra("t"), i.getStringExtra("q"), new Hands.Done() { public void done(int code) { p.setResultCode(code); p.finish(); } });
    }
}
