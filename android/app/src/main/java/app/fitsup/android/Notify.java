package app.fitsup.android;

import android.app.AlarmManager;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.media.AudioAttributes;
import android.media.AudioManager;
import android.media.RingtoneManager;
import android.net.Uri;
import android.os.Build;

import org.json.JSONArray;
import org.json.JSONObject;

import java.util.Calendar;

/** Notifiche di FitSup: timer di recupero, fine recupero e promemoria settimanali. */
final class Notify {
    static final String CH_LIVE = "rest_timer", CH_END = "rest_end_ring", CH_END_VIB = "rest_end_vibrate", CH_END_SIL = "rest_end_silent", CH_REM = "reminders";
    private static final long[] VIB = { 0, 500, 250, 500, 250, 500 };
    static final int ID_LIVE = 1, ID_END = 2, ID_REM = 100;
    static final String ACT_END = "app.fitsup.android.REST_END", ACT_REM = "app.fitsup.android.REMINDER";
    private static final String PREFS = "fitsup";

    private Notify() {}

    static void channels(Context c) {
        NotificationManager nm = c.getSystemService(NotificationManager.class);
        // Importanza normale ma muta: con «bassa» Android la nasconde tra le silenziose e non la mostra sul blocco schermo.
        nm.deleteNotificationChannel("rest_live");
        NotificationChannel live = new NotificationChannel(CH_LIVE, "Recupero in corso", NotificationManager.IMPORTANCE_DEFAULT);
        live.setDescription("Il conto alla rovescia del recupero, fisso tra le notifiche e sul blocco schermo.");
        live.setSound(null, null);
        live.enableVibration(false);
        live.setShowBadge(false);
        live.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC);
        // Fine recupero: suono, solo vibrazione o muto, come scelto con il tasto sulla barra del recupero.
        // Il suono di un canale non si può cambiare dopo la creazione: tre canali, si sceglie quello giusto a fine recupero.
        nm.deleteNotificationChannel("rest_end");
        nm.deleteNotificationChannel("rest_end_alarm");
        NotificationChannel end = new NotificationChannel(CH_END, "Fine recupero · suoneria", NotificationManager.IMPORTANCE_HIGH);
        end.setDescription("Con la suoneria attiva: suona come un timer e vibra.");
        Uri alarm = RingtoneManager.getDefaultUri(RingtoneManager.TYPE_ALARM);
        if (alarm == null) alarm = RingtoneManager.getDefaultUri(RingtoneManager.TYPE_NOTIFICATION);
        end.setSound(alarm, new AudioAttributes.Builder()
            .setUsage(AudioAttributes.USAGE_ALARM)
            .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
            .build());
        end.enableVibration(true);
        end.setVibrationPattern(VIB);
        end.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC);
        NotificationChannel endV = new NotificationChannel(CH_END_VIB, "Fine recupero · vibrazione", NotificationManager.IMPORTANCE_HIGH);
        endV.setDescription("Con il telefono in vibrazione: solo vibrazione, nessun suono.");
        endV.setSound(null, null);
        endV.enableVibration(true);
        endV.setVibrationPattern(VIB);
        endV.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC);
        NotificationChannel endS = new NotificationChannel(CH_END_SIL, "Fine recupero · silenzioso", NotificationManager.IMPORTANCE_HIGH);
        endS.setDescription("Con il telefono silenzioso: solo la notifica, senza suono né vibrazione.");
        endS.setSound(null, null);
        endS.enableVibration(false);
        endS.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC);
        NotificationChannel rem = new NotificationChannel(CH_REM, "Promemoria allenamento", NotificationManager.IMPORTANCE_DEFAULT);
        nm.createNotificationChannel(live);
        nm.createNotificationChannel(end);
        nm.createNotificationChannel(endV);
        nm.createNotificationChannel(endS);
        nm.createNotificationChannel(rem);
    }

    private static PendingIntent openApp(Context c) {
        Intent i = new Intent(c, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP);
        return PendingIntent.getActivity(c, 0, i, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
    }

    private static PendingIntent endIntent(Context c, String title, String body, String alert) {
        Intent i = new Intent(c, AlarmReceiver.class).setAction(ACT_END).putExtra("title", title).putExtra("body", body).putExtra("alert", alert);
        return PendingIntent.getBroadcast(c, ID_END, i, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
    }

    /** Equivalente della Live Activity: notifica fissa con il conto alla rovescia, più l'allarme di fine. */
    static void startRest(Context c, long ms, String title, String body, String exercise, String alert) {
        long end = System.currentTimeMillis() + ms;
        NotificationManager nm = c.getSystemService(NotificationManager.class);
        nm.cancel(ID_END);
        Notification.Builder b = new Notification.Builder(c, CH_LIVE)
            .setSmallIcon(R.drawable.ic_stat)
            .setContentTitle("Recupero · " + exercise)
            .setContentText("Poi la prossima serie")
            .setWhen(end)
            .setShowWhen(true)
            .setUsesChronometer(true)
            .setOngoing(true)
            .setOnlyAlertOnce(true)
            .setCategory(Notification.CATEGORY_STOPWATCH)
            .setVisibility(Notification.VISIBILITY_PUBLIC)
            .setColor(0xFF2BB673)
            .setTimeoutAfter(ms)
            .setContentIntent(openApp(c));
        if (Build.VERSION.SDK_INT >= 24) b.setChronometerCountDown(true);
        // Android 16: «Live Update», il timer compare come pillola nella barra di stato (come la Live Activity).
        android.os.Bundle ex = new android.os.Bundle();
        ex.putBoolean("android.requestPromotedOngoing", true);
        b.addExtras(ex);
        try { nm.notify(ID_LIVE, b.build()); } catch (SecurityException ignored) { }

        AlarmManager am = c.getSystemService(AlarmManager.class);
        PendingIntent pi = endIntent(c, title, body, alert);
        boolean exact = Build.VERSION.SDK_INT < 31 || am.canScheduleExactAlarms();
        if (exact) am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, end, pi);
        else am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, end, pi);
    }

    static void cancelRest(Context c) {
        c.getSystemService(AlarmManager.class).cancel(endIntent(c, "", "", ""));
        NotificationManager nm = c.getSystemService(NotificationManager.class);
        nm.cancel(ID_LIVE);
    }

    /** alert: «suono», «vibra» o «muto» dal tasto del recupero; altrimenti segue la modalità del telefono. */
    static void showEnd(Context c, String title, String body, String alert) {
        NotificationManager nm = c.getSystemService(NotificationManager.class);
        nm.cancel(ID_LIVE);
        String ch;
        if ("suono".equals(alert)) ch = CH_END;
        else if ("vibra".equals(alert)) ch = CH_END_VIB;
        else if ("muto".equals(alert)) ch = CH_END_SIL;
        else {
            int mode = c.getSystemService(AudioManager.class).getRingerMode();
            ch = mode == AudioManager.RINGER_MODE_NORMAL ? CH_END
                : mode == AudioManager.RINGER_MODE_VIBRATE ? CH_END_VIB : CH_END_SIL;
        }
        Notification n = new Notification.Builder(c, ch)
            .setSmallIcon(R.drawable.ic_stat)
            .setContentTitle(title == null ? "Recupero finito" : title)
            .setContentText(body == null ? "Vai con la prossima serie." : body)
            .setAutoCancel(true)
            .setCategory(Notification.CATEGORY_ALARM)
            .setContentIntent(openApp(c))
            .build();
        try { nm.notify(ID_END, n); } catch (SecurityException ignored) { }
    }

    // ---- Promemoria settimanali (weekday: 1 = domenica … 7 = sabato, come Calendar) ----

    static void saveReminders(Context c, JSONArray items) {
        SharedPreferences p = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
        int old = p.getInt("remCount", 0);
        AlarmManager am = c.getSystemService(AlarmManager.class);
        for (int i = 0; i < old; i++) am.cancel(remIntent(c, i, null));
        p.edit().putString("rem", items.toString()).putInt("remCount", items.length()).apply();
    }

    private static PendingIntent remIntent(Context c, int i, JSONObject it) {
        Intent in = new Intent(c, AlarmReceiver.class).setAction(ACT_REM).putExtra("i", i);
        if (it != null) in.putExtra("title", it.optString("title", "FitSup")).putExtra("body", it.optString("body", "È l'ora dell'allenamento."));
        return PendingIntent.getBroadcast(c, ID_REM + i, in, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
    }

    static void scheduleReminders(Context c) {
        try {
            JSONArray items = new JSONArray(c.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString("rem", "[]"));
            for (int i = 0; i < items.length(); i++) scheduleOne(c, i, items.getJSONObject(i));
        } catch (Exception ignored) { }
    }

    /** Prossima occorrenza del promemoria i; quando suona, AlarmReceiver lo riprogramma per la settimana dopo. */
    static void scheduleOne(Context c, int i, JSONObject it) {
        Calendar cal = Calendar.getInstance();
        cal.set(Calendar.DAY_OF_WEEK, it.optInt("weekday", 2));
        cal.set(Calendar.HOUR_OF_DAY, it.optInt("hour", 18));
        cal.set(Calendar.MINUTE, it.optInt("minute", 0));
        cal.set(Calendar.SECOND, 0);
        cal.set(Calendar.MILLISECOND, 0);
        while (cal.getTimeInMillis() <= System.currentTimeMillis()) cal.add(Calendar.WEEK_OF_YEAR, 1);
        AlarmManager am = c.getSystemService(AlarmManager.class);
        am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, cal.getTimeInMillis(), remIntent(c, i, it));
    }

    static void showReminder(Context c, int i, String title, String body) {
        Notification n = new Notification.Builder(c, CH_REM)
            .setSmallIcon(R.drawable.ic_stat)
            .setContentTitle(title)
            .setContentText(body)
            .setAutoCancel(true)
            .setContentIntent(openApp(c))
            .build();
        try { c.getSystemService(NotificationManager.class).notify(ID_REM + i, n); } catch (SecurityException ignored) { }
        try {
            JSONArray items = new JSONArray(c.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString("rem", "[]"));
            if (i < items.length()) scheduleOne(c, i, items.getJSONObject(i));
        } catch (Exception ignored) { }
    }
}
