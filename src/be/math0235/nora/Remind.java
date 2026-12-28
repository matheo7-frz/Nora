package be.math0235.nora;

import android.app.*;
import android.content.*;
import android.os.*;

/** Un rappel sonne par Android, même si Nora a été fermée entre-temps. */
public class Remind extends BroadcastReceiver {
    static PendingIntent of(Context c, int id, String text, int more) { return PendingIntent.getBroadcast(c, id, new Intent(c, Remind.class).setAction("nora.remind").putExtra("text", text).putExtra("id", id), more | 0x04000000); }
    static void set(Context c, int id, long at, String text) { AlarmManager a = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE); PendingIntent p = of(c, id, text, PendingIntent.FLAG_UPDATE_CURRENT); try { a.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p); } catch (SecurityException e) { a.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, p); } }
    static void cancel(Context c, int id) { ((AlarmManager) c.getSystemService(Context.ALARM_SERVICE)).cancel(of(c, id, "", PendingIntent.FLAG_UPDATE_CURRENT)); }
    @Override public void onReceive(Context c, Intent i) {
        String t = i.getStringExtra("text"); NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
        Notification.Builder b = new Notification.Builder(c).setSmallIcon(android.R.drawable.ic_popup_reminder).setContentTitle("Rappel de Nora").setContentText(t).setStyle(new Notification.BigTextStyle().bigText(t)).setAutoCancel(true).setPriority(Notification.PRIORITY_HIGH).setDefaults(Notification.DEFAULT_ALL).setContentIntent(PendingIntent.getActivity(c, 2, new Intent(c, MainActivity.class), 0x04000000));
        if (Build.VERSION.SDK_INT >= 26) try { Class<?> k = Class.forName("android.app.NotificationChannel"); Object ch = k.getConstructor(String.class, CharSequence.class, int.class).newInstance("rappels", "Rappels de Nora", 4); NotificationManager.class.getMethod("createNotificationChannel", k).invoke(m, ch); Notification.Builder.class.getMethod("setChannelId", String.class).invoke(b, "rappels"); } catch (Exception e) {}
        m.notify(i.getIntExtra("id", 5), b.build());
    }
}
