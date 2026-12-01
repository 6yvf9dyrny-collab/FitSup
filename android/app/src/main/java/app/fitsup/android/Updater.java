package app.fitsup.android;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageInfo;
import android.net.Uri;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.provider.Settings;
import android.widget.Toast;

import androidx.core.content.FileProvider;

import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;

/*
 * Aggiornamento dell'app Android (la parte nativa: notifiche, timer, icona; le schermate arrivano già dal sito).
 *
 * All'apertura, al massimo ogni 6 ore, legge https://fitme-2e0.pages.dev/android/version.json:
 *   { "code": 6, "name": "1.5", "url": "https://…/FitSup-1.5.apk", "sha256": "…", "note": "…" }
 * Se «code» è più alto della versione installata chiede «Aggiorna / Più tardi». Con «Aggiorna» scarica l'APK,
 * controlla l'impronta SHA-256 e apre l'installazione di Android (che chiede sempre una conferma).
 * Android accetta l'aggiornamento solo se l'APK è firmato con la stessa chiave dell'app installata.
 */
final class Updater {
    static final String VERSION_URL = MainActivity.SITE + "android/version.json";
    private static final long EVERY_MS = 6 * 3600_000L, LATER_MS = 24 * 3600_000L;
    private static final Handler UI = new Handler(Looper.getMainLooper());
    private static volatile boolean busy;
    private static File pending;   // APK scaricato, in attesa del permesso «installa app sconosciute»

    private Updater() {}

    private static SharedPreferences prefs(Context c) { return c.getSharedPreferences("updater", Context.MODE_PRIVATE); }

    static long installedCode(Context c) {
        try {
            PackageInfo p = c.getPackageManager().getPackageInfo(c.getPackageName(), 0);
            return Build.VERSION.SDK_INT >= 28 ? p.getLongVersionCode() : p.versionCode;
        } catch (Exception e) { return Long.MAX_VALUE; }
    }

    /** Controllo all'apertura: in sottofondo, silenzioso se non c'è niente di nuovo o se manca la rete. */
    static void check(Activity a) {
        SharedPreferences sp = prefs(a);
        long now = System.currentTimeMillis();
        if (busy || now - sp.getLong("checked", 0) < EVERY_MS) return;
        busy = true;
        new Thread(() -> {
            try {
                JSONObject v = new JSONObject(new String(get(VERSION_URL + "?t=" + now, 64 * 1024), "UTF-8"));
                sp.edit().putLong("checked", now).apply();
                long code = v.getLong("code");
                if (code <= installedCode(a)) return;
                if (code == sp.getLong("laterCode", 0) && now - sp.getLong("laterAt", 0) < LATER_MS) return;
                UI.post(() -> ask(a, v, code));
            } catch (Exception ignored) {
                // niente rete o file assente: si riprova alla prossima apertura
            } finally { busy = false; }
        }).start();
    }

    private static void ask(Activity a, JSONObject v, long code) {
        if (a.isFinishing() || a.isDestroyed()) return;
        String note = v.optString("note", "");
        new AlertDialog.Builder(a)
            .setTitle("Aggiornamento disponibile")
            .setMessage("FitSup " + v.optString("name", "") + " è pronta." + (note.isEmpty() ? "" : "\n\n" + note)
                + "\n\nI tuoi dati restano dove sono.")
            .setPositiveButton("Aggiorna", (d, w) -> download(a, v))
            .setNegativeButton("Più tardi", (d, w) -> prefs(a).edit().putLong("laterCode", code).putLong("laterAt", System.currentTimeMillis()).apply())
            .show();
    }

    private static void download(Activity a, JSONObject v) {
        Toast.makeText(a, "Scarico l’aggiornamento…", Toast.LENGTH_SHORT).show();
        new Thread(() -> {
            try {
                byte[] apk = get(v.getString("url"), 100 * 1024 * 1024);
                String want = v.optString("sha256", "").toLowerCase();
                if (!want.isEmpty() && !want.equals(sha256(apk))) throw new Exception("impronta diversa");
                File dir = new File(a.getCacheDir(), "shared");
                dir.mkdirs();
                File f = new File(dir, "FitSup-update.apk");
                try (FileOutputStream o = new FileOutputStream(f)) { o.write(apk); }
                pending = f;
                UI.post(() -> install(a));
            } catch (Exception e) {
                UI.post(() -> Toast.makeText(a, "Aggiornamento non riuscito: riprova più tardi.", Toast.LENGTH_LONG).show());
            }
        }).start();
    }

    /** Chiamato anche da onResume: dopo aver dato il permesso nelle impostazioni si riparte da qui. */
    static void install(Activity a) {
        File f = pending;
        if (f == null || !f.exists()) return;
        if (Build.VERSION.SDK_INT >= 26 && !a.getPackageManager().canRequestPackageInstalls()) {
            if (prefs(a).getBoolean("askedPerm", false)) { prefs(a).edit().putBoolean("askedPerm", false).apply(); pending = null; return; }
            prefs(a).edit().putBoolean("askedPerm", true).apply();
            Toast.makeText(a, "Consenti a FitSup di installare l’aggiornamento, poi torna indietro.", Toast.LENGTH_LONG).show();
            a.startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + a.getPackageName())));
            return;
        }
        prefs(a).edit().putBoolean("askedPerm", false).apply();
        pending = null;
        Uri uri = FileProvider.getUriForFile(a, a.getPackageName() + ".files", f);
        Intent i = new Intent(Intent.ACTION_VIEW).setDataAndType(uri, "application/vnd.android.package-archive")
            .addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION | Intent.FLAG_ACTIVITY_NEW_TASK);
        try { a.startActivity(i); } catch (Exception e) { Toast.makeText(a, "Non riesco ad aprire l’installazione.", Toast.LENGTH_LONG).show(); }
    }

    private static byte[] get(String url, int max) throws Exception {
        for (int hop = 0; hop < 5; hop++) {   // GitHub rimanda a un altro indirizzo per il file
            HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
            c.setConnectTimeout(15000);
            c.setReadTimeout(60000);
            c.setInstanceFollowRedirects(false);
            int st = c.getResponseCode();
            if (st >= 300 && st < 400) {
                String loc = c.getHeaderField("Location");
                c.disconnect();
                if (loc == null || !loc.startsWith("https://")) throw new Exception("rimando non valido");
                url = loc;
                continue;
            }
            if (st != 200) { c.disconnect(); throw new Exception("HTTP " + st); }
            try (InputStream in = c.getInputStream()) {
                ByteArrayOutputStream out = new ByteArrayOutputStream();
                byte[] b = new byte[64 * 1024];
                int n;
                while ((n = in.read(b)) > 0) { out.write(b, 0, n); if (out.size() > max) throw new Exception("file troppo grande"); }
                return out.toByteArray();
            } finally { c.disconnect(); }
        }
        throw new Exception("troppi rimandi");
    }

    private static String sha256(byte[] d) throws Exception {
        StringBuilder s = new StringBuilder();
        for (byte b : MessageDigest.getInstance("SHA-256").digest(d)) s.append(String.format("%02x", b));
        return s.toString();
    }
}
