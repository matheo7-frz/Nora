package be.math0235.nora;

import android.app.*;
import android.content.*;
import android.os.*;

/** Garde Nora réveillée quand l'écran est éteint. Une notification reste affichée tant qu'elle écoute. */
public class NoraService extends Service {
    PowerManager.WakeLock wl;
    @Override public IBinder onBind(Intent i) { return null; }
    @Override public int onStartCommand(Intent i, int f, int id) {
        if (i != null && "stop".equals(i.getAction())) { getSharedPreferences("nora", MODE_PRIVATE).edit().putString("always", "0").apply(); MainActivity a = MainActivity.me; if (a != null) a.emit("always", "0"); stopSelf(); return START_NOT_STICKY; }
        Notification.Builder b = new Notification.Builder(this).setSmallIcon(android.R.drawable.ic_btn_speak_now).setContentTitle("Nora t'écoute").setContentText("Dis « Dis Nora »").setOngoing(true)
            .setContentIntent(PendingIntent.getActivity(this, 0, new Intent(this, MainActivity.class), 0x04000000))
            .addAction(new Notification.Action.Builder(android.R.drawable.ic_media_pause, "Arrêter l'écoute", PendingIntent.getService(this, 1, new Intent(this, NoraService.class).setAction("stop"), 0x04000000)).build());
        if (Build.VERSION.SDK_INT >= 26) try { // canal de notification (Android 8 et plus)
            Class<?> c = Class.forName("android.app.NotificationChannel");
            Object ch = c.getConstructor(String.class, CharSequence.class, int.class).newInstance("nora", "Nora t'écoute", 2);
            NotificationManager.class.getMethod("createNotificationChannel", c).invoke(getSystemService(NOTIFICATION_SERVICE), ch);
            Notification.Builder.class.getMethod("setChannelId", String.class).invoke(b, "nora");
        } catch (Exception e) {}
        startForeground(1, b.build());
        if (wl == null) { wl = ((PowerManager) getSystemService(POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "nora:ecoute"); wl.acquire(); }
        return START_NOT_STICKY;
    }
    @Override public void onTaskRemoved(Intent i) { stopSelf(); }
    @Override public void onDestroy() { if (wl != null) wl.release(); super.onDestroy(); }
}
