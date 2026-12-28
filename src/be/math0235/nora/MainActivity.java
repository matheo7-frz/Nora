package be.math0235.nora;

import android.Manifest;
import android.app.Activity;
import android.content.*;
import android.content.pm.*;
import android.graphics.Color;
import android.hardware.camera2.*;
import android.media.*;
import android.net.Uri;
import android.os.*;
import android.provider.*;
import android.speech.*;
import android.speech.tts.*;
import android.view.*;
import android.webkit.*;
import android.widget.*;
import java.io.*;
import java.net.*;
import android.webkit.CookieManager;
import java.util.*;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.*;

public class MainActivity extends Activity {
    static final String DESKTOP = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36";
    static final List<String> HOSTS = Arrays.asList("generativelanguage.googleapis.com", "api.anthropic.com",
        "api.open-meteo.com", "geocoding-api.open-meteo.com", "discord.com");
    final Handler h = new Handler(Looper.getMainLooper());
    final ExecutorService net = Executors.newCachedThreadPool();
    WebView web, sc, player; FrameLayout root; LinearLayout scBox;
    SpeechRecognizer rec; TextToSpeech tts; AudioManager am; SharedPreferences sp;
    boolean ttsOk, pageOk, front, muted, playing; int scTry, recId;
    android.net.wifi.WifiManager.MulticastLock wifi; long warmed;
    final Link link = new Link(new Link.Host() {
        public String key() { return sp.getString("_link", ""); }
        public void saveKey(String k) { sp.edit().putString("_link", k).apply(); }
        public void state(boolean on, String pc) { emit("link", obj("on", on, "pc", pc)); }
        public void message(String j) { try { emit("pcmsg", new JSONObject(j)); } catch (JSONException e) {} }
    });

    static MainActivity me; long googleOff;
    // ---------- module « Nora Messages » (même signature que Nora, installé par câble) ----------
    volatile boolean watching; static final Set<String> SHORTS = new HashSet<String>(Arrays.asList("bit.ly", "tinyurl.com", "t.co", "is.gd", "cutt.ly", "ow.ly", "rb.gy", "shorturl.at", "tiny.cc", "qr.link", "buff.ly", "rebrand.ly", "urlz.fr", "qrco.de", "q-r.to", "qr.ae", "l.ead.me", "me-qr.com"));
    static final String LINK = "be.math0235.nora.LINK", MOD = "be.math0235.nora.messages";
    final LinkedHashMap<String, JSONObject> msgs = new LinkedHashMap<String, JSONObject>();
    final BroadcastReceiver events = new BroadcastReceiver() { @Override public void onReceive(Context c, Intent i) {
        String t = i.getStringExtra("t"), key = i.getStringExtra("key"), say = i.getStringExtra("say");
        if ("gone".equals(t)) { JSONObject g = msgs.get(key); if (g != null) try { g.put("canReply", false); } catch (JSONException e) {} return; } // on garde le texte, on ne peut juste plus répondre
        if ("msg".equals(t)) { JSONObject old = msgs.remove(key); if (old != null && !old.optString("text").equals(i.getStringExtra("text"))) try { old.put("canReply", false); msgs.put(key + "#" + old.optLong("time"), old); } catch (JSONException e) {} msgs.put(key, obj("key", key, "app", i.getStringExtra("app"), "from", i.getStringExtra("from"), "text", i.getStringExtra("text"), "time", i.getLongExtra("time", 0), "canReply", i.getBooleanExtra("canReply", false))); while (msgs.size() > 40) msgs.remove(msgs.keySet().iterator().next()); }
        if (say != null && pageOk && web != null && ttsOk && (front || always())) { emit("call".equals(t) ? "call" : "message", say); setResultCode(1); }
    }};
    void module(Intent i) { sendOrderedBroadcast(i.setAction("be.math0235.nora.CMD").setComponent(new ComponentName(MOD, MOD + ".Cmd")), LINK); }
    /** Page qui continue de vivre quand l'écran est éteint. */
    class KeepWeb extends WebView { KeepWeb(Context c) { super(c); } @Override protected void onWindowVisibilityChanged(int v) { super.onWindowVisibilityChanged(always() ? View.VISIBLE : v); } }
    final Ear ear = new Ear(new Ear.Mic() {
        AudioRecord r;
        public boolean open() { try {
            r = new AudioRecord(MediaRecorder.AudioSource.VOICE_RECOGNITION, 16000, AudioFormat.CHANNEL_IN_MONO, AudioFormat.ENCODING_PCM_16BIT, Math.max(12800, AudioRecord.getMinBufferSize(16000, AudioFormat.CHANNEL_IN_MONO, AudioFormat.ENCODING_PCM_16BIT)));
            if (r.getState() != AudioRecord.STATE_INITIALIZED) { r.release(); return false; } r.startRecording(); return r.getRecordingState() == AudioRecord.RECORDSTATE_RECORDING;
        } catch (Exception e) { return false; } }
        public int read(short[] b) { return r.read(b, 0, b.length); }
        public void close() { try { r.stop(); } catch (Exception e) {} try { r.release(); } catch (Exception e) {} }
    }, new Ear.Out() {
        public void wake() { emit("wake", null); }
        public void partial(String t) { emit("stt", obj("partial", new JSONArray().put(t))); }
        public void text(String t) { emit("stt", obj("alts", new JSONArray().put(t))); }
        public void error(int c) { emit("stt", obj("error", c)); }
    });
    File earDir() { return new File(getFilesDir(), "fr"); }
    void loadEar() { net.execute(new Runnable() { public void run() { if (ear.load(earDir(), new String[]{"nora", "norah", "noura", "nos ras", "nord a", "nos rats"}, "dis")) { emit("ear", obj("ok", 1)); h.post(new Runnable() { public void run() { service(); } }); } } }); }
    boolean always() { return ear.ready && !"0".equals(sp.getString("always", "1")) && checkSelfPermission(Manifest.permission.RECORD_AUDIO) == 0; }
    void service() {
        Intent i = new Intent(this, NoraService.class);
        try { if (always() && !"0".equals(sp.getString("hot", "1"))) { if (front) startService(i); } else stopService(i); } catch (Exception e) {}
    }
    boolean online() { android.net.NetworkInfo n = ((android.net.ConnectivityManager) getSystemService(CONNECTIVITY_SERVICE)).getActiveNetworkInfo(); return n != null && n.isConnected(); }
    /** Silence à attendre avant de considérer que tu as fini de parler. */
    long pause() { try { return Math.max(700, Math.min(5000, Long.parseLong(sp.getString("pause", "1700")))); } catch (Exception e) { return 1700; } }
    void earCommand() {
        ear.pause = pause() + 300;
        mute(false); try { final ToneGenerator t = new ToneGenerator(AudioManager.STREAM_MUSIC, 60); t.startTone(ToneGenerator.TONE_PROP_BEEP, 90); h.postDelayed(new Runnable() { public void run() { t.release(); } }, 300); } catch (Exception e) {}
        final int id = recId; h.postDelayed(new Runnable() { public void run() { if (id == recId) { ear.set(Ear.CMD); emit("ready", null); } } }, 130);
    }

    // ---------- démarrage ----------
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        am = (AudioManager) getSystemService(AUDIO_SERVICE);
        sp = getSharedPreferences("nora", MODE_PRIVATE);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        if (sp.getBoolean("_muted", false)) { muted = true; mute(false); }
        root = new FrameLayout(this); root.setBackgroundColor(Color.BLACK); root.setFitsSystemWindows(true);

        sc = remote(DESKTOP);
        scBox = new LinearLayout(this); scBox.setOrientation(LinearLayout.VERTICAL); scBox.setBackgroundColor(Color.BLACK);
        Button close = new Button(this); close.setText("J'ai fini, retour à Nora");
        close.setOnClickListener(new View.OnClickListener() { public void onClick(View v) { closeLogin(); } });
        scBox.addView(close, new LinearLayout.LayoutParams(-1, -2));
        scBox.addView(sc, new LinearLayout.LayoutParams(-1, 0, 1));
        root.addView(scBox, new FrameLayout.LayoutParams(-1, -1));

        web = new KeepWeb(this);
        web.setBackgroundColor(Color.BLACK);
        web.getSettings().setJavaScriptEnabled(true);
        web.addJavascriptInterface(new Bridge(), "Native");
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, String u) { return true; }
            @Override public void onPageFinished(WebView v, String u) { pageOk = true; oauth(getIntent()); }
        });
        // caméra du lecteur de QR codes : seulement pour la page de Nora, jamais pour un site
        web.getSettings().setMediaPlaybackRequiresUserGesture(false);
        web.setWebChromeClient(new WebChromeClient() {
            @Override public void onPermissionRequest(final PermissionRequest q) { runOnUiThread(new Runnable() { public void run() { String[] v = {PermissionRequest.RESOURCE_VIDEO_CAPTURE}; if ("file".equals(q.getOrigin().getScheme()) && Arrays.asList(q.getResources()).contains(v[0]) && checkSelfPermission(Manifest.permission.CAMERA) == 0) q.grant(v); else q.deny(); } }); }
            @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams p) { if (picked != null) picked.onReceiveValue(null); picked = cb; try { startActivityForResult(new Intent(Intent.ACTION_GET_CONTENT).setType("image/*").addCategory(Intent.CATEGORY_OPENABLE), 9); return true; } catch (Exception e) { picked = null; return false; } }
        });
        root.addView(web, new FrameLayout.LayoutParams(-1, -1));

        player = remote(null);
        player.getSettings().setMediaPlaybackRequiresUserGesture(false);
        player.setVisibility(View.GONE);
        root.addView(player, new FrameLayout.LayoutParams(-1, dp(130), Gravity.BOTTOM));
        setContentView(root);
        web.loadUrl("file:///android_asset/index.html");

        tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() { public void onInit(int s) {
            ttsOk = s == TextToSpeech.SUCCESS;
            if (ttsOk) { tts.setLanguage(Locale.FRANCE); applyVoice(); }
        }});
        tts.setOnUtteranceProgressListener(new UtteranceProgressListener() {
            public void onStart(String id) {}
            public void onDone(String id) { if (id.startsWith("end")) emit("spoken", null); }
            public void onError(String id) { if (id.startsWith("end")) emit("spoken", null); }
        });
        me = this; registerReceiver(events, new IntentFilter("be.math0235.nora.EVENT"), LINK, null); module(new Intent().putExtra("t", "sync")); loadEar();
        try { wifi = ((android.net.wifi.WifiManager) getApplicationContext().getSystemService(WIFI_SERVICE)).createMulticastLock("nora"); wifi.acquire(); } catch (Exception e) {}
        link.start();
        h.post(poll);
    }
    WebView remote(String ua) {
        final WebView w = new KeepWeb(this);
        WebSettings s = w.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true);
        if (ua != null) { s.setUserAgentString(ua); s.setUseWideViewPort(true); s.setLoadWithOverviewMode(true); s.setBuiltInZoomControls(true); s.setDisplayZoomControls(false); }
        w.setBackgroundColor(Color.BLACK);
        CookieManager.getInstance().setAcceptThirdPartyCookies(w, true);
        w.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, String u) {
                if (v == sc && web.getVisibility() != View.VISIBLE && u.startsWith("discord-")) { closeLogin(); oauth(new Intent(Intent.ACTION_VIEW, Uri.parse(u))); return true; }
                return !u.startsWith("https://");
            }
        });
        return w;
    }
    int dp(int v) { return Math.round(v * getResources().getDisplayMetrics().density); }
    void emit(final String type, final Object data) {
        h.post(new Runnable() { public void run() {
            if (!pageOk || web == null) return;
            String d = data == null ? "null" : data instanceof String ? JSONObject.quote((String) data) : data.toString();
            web.evaluateJavascript("onNative(" + JSONObject.quote(type) + "," + d + ")", null);
        }});
    }
    JSONObject obj(Object... kv) {
        JSONObject o = new JSONObject();
        try { for (int i = 0; i < kv.length; i += 2) o.put((String) kv[i], kv[i + 1]); } catch (JSONException e) {}
        return o;
    }
    @Override protected void onResume() { super.onResume(); front = true; service(); emit("front", null); checkUpdate(); }
    @Override protected void onPause() { front = false; if (!always()) { stopRec(); mute(false); } emit("back", null); super.onPause(); }
    @Override protected void onDestroy() {
        me = null; try { unregisterReceiver(events); } catch (Exception e) {} ear.stop(); stopService(new Intent(this, NoraService.class)); link.stop(); try { wifi.release(); } catch (Exception e) {} h.removeCallbacksAndMessages(null); stopRec(); mute(false);
        if (tts != null) tts.shutdown();
        web.destroy(); sc.destroy(); player.destroy(); web = null; net.shutdownNow(); super.onDestroy();
    }
    ValueCallback<Uri[]> picked;
    @Override protected void onActivityResult(int c, int r, Intent d) { if (c != 9 || picked == null) return; picked.onReceiveValue(r == RESULT_OK && d != null && d.getData() != null ? new Uri[]{d.getData()} : null); picked = null; }
    @Override public void onBackPressed() {
        if (web.getVisibility() == View.VISIBLE) { web.evaluateJavascript("scanClose()", new ValueCallback<String>() { public void onReceiveValue(String v) { if (!"true".equals(v)) moveTaskToBack(true); } }); return; }
        if (web.getVisibility() != View.VISIBLE) { if (sc.canGoBack()) sc.goBack(); else closeLogin(); } else moveTaskToBack(true);
    }
    @Override protected void onNewIntent(Intent i) {
        super.onNewIntent(i);
        if ("nora.mod".equals(i.getAction())) {
            int st = i.getIntExtra(PackageInstaller.EXTRA_STATUS, 1); Intent ask = i.getParcelableExtra(Intent.EXTRA_INTENT);
            if (st == PackageInstaller.STATUS_PENDING_USER_ACTION && ask != null) startActivity(ask); else emit("mod", obj("ok", st == PackageInstaller.STATUS_SUCCESS, "stop", st == PackageInstaller.STATUS_FAILURE_ABORTED, "why", i.getStringExtra(PackageInstaller.EXTRA_STATUS_MESSAGE)));
            return;
        }
        if ("nora.install".equals(i.getAction())) {
            int st = i.getIntExtra(PackageInstaller.EXTRA_STATUS, 1); Intent ask = i.getParcelableExtra(Intent.EXTRA_INTENT);
            if (st == PackageInstaller.STATUS_PENDING_USER_ACTION && ask != null) startActivity(ask); else if (st != PackageInstaller.STATUS_SUCCESS) emit("upd", obj("err", "Android a refusé l'installation."));
            return;
        }
        setIntent(i); oauth(i);
    }
    // ---------- mises à jour, depuis le GitHub de Nora ----------
    static final String UPD = "https://raw.githubusercontent.com/matheo7-frz/Nora/main/dist/"; long updAt; JSONObject upd;
    byte[] grab(String f) throws IOException {
        HttpURLConnection c = (HttpURLConnection) new URL(UPD + f + "?t=" + System.currentTimeMillis()).openConnection(); c.setConnectTimeout(12000); c.setReadTimeout(30000); if (c.getResponseCode() != 200) throw new IOException("" + c.getResponseCode());
        InputStream in = c.getInputStream(); ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[65536]; int n; while ((n = in.read(b)) > 0) o.write(b, 0, n); in.close(); return o.toByteArray();
    }
    void checkUpdate() {
        if (System.currentTimeMillis() - updAt < 15 * 60000L) return; updAt = System.currentTimeMillis();
        net.execute(new Runnable() { public void run() { try { JSONObject v = new JSONObject(new String(grab("version.json"), "UTF-8")); if (v.getInt("code") > getPackageManager().getPackageInfo(getPackageName(), 0).versionCode) { upd = v; emit("upd", obj("name", v.getString("name"))); } } catch (Exception e) {} } });
    }
    /** Installe un des deux petits modules de Nora. Android demande toujours ton accord. */
    void installModule(final String file, final String sha) { net.execute(new Runnable() { public void run() { try {
        JSONObject v = new JSONObject(new String(grab("version.json"), "UTF-8")); byte[] b = grab(file); if (!Link.hex(java.security.MessageDigest.getInstance("SHA-256").digest(b)).equals(v.getString(sha))) throw new IOException("fichier abîmé");
        PackageInstaller pi = getPackageManager().getPackageInstaller(); int id = pi.createSession(new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL));
        PackageInstaller.Session s = pi.openSession(id); OutputStream o = s.openWrite("mod", 0, b.length); o.write(b); s.fsync(o); o.close();
        s.commit(android.app.PendingIntent.getActivity(MainActivity.this, 8, new Intent(MainActivity.this, MainActivity.class).setAction("nora.mod"), Build.VERSION.SDK_INT >= 31 ? 0x02000000 : 0).getIntentSender()); s.close();
    } catch (Exception e) { emit("mod", obj("ok", false, "why", "" + e.getMessage())); } } }); }
    boolean has(String pkg) { try { getPackageManager().getPackageInfo(pkg, 0); return true; } catch (Exception e) { return false; } }
    void installUpdate() { net.execute(new Runnable() { public void run() { try {
        byte[] b = grab("Nora.apk"); if (!Link.hex(java.security.MessageDigest.getInstance("SHA-256").digest(b)).equals(upd.getString("apkSha"))) throw new IOException("fichier abîmé");
        PackageInstaller pi = getPackageManager().getPackageInstaller(); int id = pi.createSession(new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL));
        PackageInstaller.Session s = pi.openSession(id); OutputStream o = s.openWrite("nora", 0, b.length); o.write(b); s.fsync(o); o.close();
        s.commit(android.app.PendingIntent.getActivity(MainActivity.this, 7, new Intent(MainActivity.this, MainActivity.class).setAction("nora.install"), Build.VERSION.SDK_INT >= 31 ? 0x02000000 : 0).getIntentSender()); s.close();
    } catch (Exception e) { emit("upd", obj("err", "La mise à jour a raté (" + e.getMessage() + ").")); } } }); }
    @Override public void onRequestPermissionsResult(int c, String[] p, int[] r) { if (c == 8) { emit("cam", r.length > 0 && r[0] == 0 ? "1" : "0"); return; } if (c == 7) { emit("smsperm", r.length > 0 && r[0] == 0 ? "1" : "0"); return; } emit("mic", r.length > 0 && r[0] == 0 ? "1" : "0"); }

    // ---------- Discord (connexion officielle, dans le navigateur) ----------
    void oauth(Intent i) {
        Uri u = i == null ? null : i.getData();
        if (u == null || u.getScheme() == null || !u.getScheme().startsWith("discord-") || !pageOk) return;
        setIntent(new Intent());
        emit("discord", u.getEncodedQuery() == null ? "" : u.getEncodedQuery());
    }

    // ---------- micro ----------
    void mute(boolean on) {
        if (on == muted) return;
        muted = on; sp.edit().putBoolean("_muted", on).commit();
        try { am.adjustStreamVolume(AudioManager.STREAM_MUSIC, on ? AudioManager.ADJUST_MUTE : AudioManager.ADJUST_UNMUTE, 0); } catch (Exception e) {}
    }
    void stopRec() { recId++; ear.set(Ear.OFF); if (rec != null) { try { rec.destroy(); } catch (Exception e) {} rec = null; } }
    void listen(final boolean quiet) {
        stopRec();
        if (!front && !always()) return;
        if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) { emit("stt", obj("error", 9)); return; }
        if (ear.ready && quiet) { mute(false); ear.set(Ear.WAKE); return; }
        if (ear.ready && (!online() || System.currentTimeMillis() < googleOff || !SpeechRecognizer.isRecognitionAvailable(this))) { earCommand(); return; }
        if (!SpeechRecognizer.isRecognitionAvailable(this)) { emit("stt", obj("error", 100)); return; }
        mute(quiet); ear.freeMic();
        final int id = recId;
        rec = SpeechRecognizer.createSpeechRecognizer(this);
        rec.setRecognitionListener(new RecognitionListener() {
            public void onReadyForSpeech(Bundle p) { if (id == recId) emit("ready", null); }
            public void onBeginningOfSpeech() {}
            public void onRmsChanged(float v) { if (id == recId) emit("rms", obj("v", Math.round(v * 10) / 10.0)); }
            public void onBufferReceived(byte[] b) {}
            public void onEndOfSpeech() {}
            public void onError(int e) { if (id == recId) { recId++;
                if (ear.ready && !quiet && e != SpeechRecognizer.ERROR_NO_MATCH && e != SpeechRecognizer.ERROR_SPEECH_TIMEOUT) { googleOff = System.currentTimeMillis() + 60000; try { rec.destroy(); } catch (Exception x) {} rec = null; earCommand(); return; }
                emit("stt", obj("error", e)); } }
            public void onResults(Bundle r) { if (id == recId) { recId++; out("alts", r); } }
            public void onPartialResults(Bundle r) { if (id == recId) out("partial", r); }
            public void onEvent(int t, Bundle b) {}
            void out(String k, Bundle r) {
                ArrayList<String> l = r.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION);
                emit("stt", obj(k, new JSONArray(l == null ? new ArrayList<String>() : l)));
            }
        });
        Intent i = new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH);
        i.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM);
        i.putExtra(RecognizerIntent.EXTRA_LANGUAGE, "fr-FR");
        i.putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true);
        i.putExtra(RecognizerIntent.EXTRA_MAX_RESULTS, 5);
        i.putExtra(RecognizerIntent.EXTRA_SPEECH_INPUT_COMPLETE_SILENCE_LENGTH_MILLIS, pause() + 300L);
        i.putExtra(RecognizerIntent.EXTRA_SPEECH_INPUT_POSSIBLY_COMPLETE_SILENCE_LENGTH_MILLIS, pause() + 300L);
        i.putExtra(RecognizerIntent.EXTRA_CALLING_PACKAGE, getPackageName());
        try { rec.startListening(i); } catch (Exception e) { emit("stt", obj("error", 5)); }
    }

    // ---------- voix ----------
    List<Voice> voices() {
        List<Voice> l = new ArrayList<Voice>();
        try { for (Voice v : tts.getVoices()) if ("fr".equals(v.getLocale().getLanguage()) && !v.getFeatures().contains(TextToSpeech.Engine.KEY_FEATURE_NOT_INSTALLED)) l.add(v); } catch (Exception e) {}
        Collections.sort(l, new Comparator<Voice>() { public int compare(Voice a, Voice b) { return a.getName().compareTo(b.getName()); } });
        return l;
    }
    void applyVoice() {
        String n = sp.getString("voice", "");
        List<Voice> l = voices();
        for (Voice v : l) if (n.isEmpty() && !v.isNetworkConnectionRequired()) { tts.setVoice(v); break; }
        for (Voice v : l) if (v.getName().equals(n)) tts.setVoice(v);
        float r = 1f; try { r = Float.parseFloat(sp.getString("rate", "1")); } catch (Exception e) {}
        tts.setSpeechRate(r);
    }

    // ---------- SoundCloud ----------
    static final String FIND = "(function(){var o=[],s={},bad='search you pages tags charts discover popular terms-of-use imprint getstarted company topic community-guidelines transparency-reports feed upload stations settings messages notifications'.split(' '),bad2='sets tracks albums followers following likes reposts popular-tracks comments spotlight'.split(' ');"
        + "document.querySelectorAll('main a[href],#content a[href]').forEach(function(a){if(!/(^|\\.)soundcloud\\.com$/.test(a.hostname))return;var p=a.pathname.split('/').filter(Boolean),t=(a.textContent||a.getAttribute('aria-label')||'').trim();"
        + "if(p.length!=2||!t||bad.indexOf(p[0])>=0||bad2.indexOf(p[1])>=0)return;var k=p.join('/');if(s[k])return;s[k]=1;var li=a.closest('li'),u=li&&li.querySelector('a[href=\"/'+p[0]+'\"]');"
        + "o.push({url:'https://soundcloud.com/'+k,title:t.slice(0,120),artist:u?u.textContent.trim().slice(0,60):p[0]});});return JSON.stringify(o.slice(0,90));})()";
    int same; boolean deep; // les likes : on descend dans la page pour tout charger
    void scLoad(final String url) {
        final int id = ++scTry;
        sc.loadUrl("about:blank");
        h.postDelayed(new Runnable() { public void run() { if (id == scTry) { sc.loadUrl(url); scScan(id, 0, 0); } } }, 60);
    }
    void scScan(final int id, final int n, final int before) {
        h.postDelayed(new Runnable() { public void run() {
            if (id != scTry || web == null) return;
            sc.evaluateJavascript(deep ? "window.scrollTo(0,1e7);" + FIND : FIND, new ValueCallback<String>() { public void onReceiveValue(String v) {
                if (id != scTry) return;
                JSONArray a = new JSONArray();
                try { Object s = new JSONTokener(v).nextValue(); if (s instanceof String) a = new JSONArray((String) s); } catch (Exception e) {}
                // on attend que la liste arrête de grandir
                if ((a.length() > 0 && a.length() == before && (!deep || ++same > 3)) || a.length() >= 90 || n >= 24) { emit("tracks", a); sc.loadUrl("about:blank"); }
                else { if (a.length() != before) same = 0; scScan(id, n + 1, a.length()); }
            }});
        }}, 600);
    }
    void openLogin() { scTry++; web.setVisibility(View.INVISIBLE); player.setVisibility(View.GONE); stopRec(); mute(false); sc.loadUrl("https://soundcloud.com/signin"); }
    void closeLogin() {
        CookieManager.getInstance().flush(); sc.loadUrl("about:blank"); web.setVisibility(View.VISIBLE);
        if (playing) player.setVisibility(View.VISIBLE);
        emit("sclogin", scLogged() ? "1" : "0");
    }
    boolean scLogged() { String c = CookieManager.getInstance().getCookie("https://soundcloud.com"); return c != null && c.contains("oauth_token="); }
    final Runnable poll = new Runnable() { public void run() {
        if (playing) player.evaluateJavascript("window.st?JSON.stringify(st):''", new ValueCallback<String>() { public void onReceiveValue(String v) {
            try { Object s = new JSONTokener(v).nextValue(); if (s instanceof String && ((String) s).length() > 2) emit("player", new JSONObject((String) s)); } catch (Exception e) {}
        }});
        h.postDelayed(this, 1000);
    }};

    // ---------- pont avec la page de Nora (jamais donné aux sites web) ----------
    class Bridge {
        void ui(Runnable r) { h.post(r); }
        @JavascriptInterface public String get(String k) { return sp.getString(k, ""); }
        @JavascriptInterface public void set(final String k, String v) {
            sp.edit().putString(k, v).apply();
            if (k.equals("always") || k.equals("hot")) ui(new Runnable() { public void run() { service(); } });
            if (k.equals("voice") || k.equals("rate")) ui(new Runnable() { public void run() { if (ttsOk) applyVoice(); } });
        }
        @JavascriptInterface public boolean micOk() { return checkSelfPermission(Manifest.permission.RECORD_AUDIO) == 0; }
        @JavascriptInterface public void askMic() { requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, 1); }
        @JavascriptInterface public void listen(final boolean quiet) { ui(new Runnable() { public void run() { listen0(quiet); } }); }
        void listen0(boolean q) { MainActivity.this.listen(q); }
        @JavascriptInterface public void stopListen() { ui(new Runnable() { public void run() { stopRec(); mute(false); } }); }
        @JavascriptInterface public void speak(final String t) { ui(new Runnable() { public void run() {
            stopRec(); mute(false);
            if (!ttsOk) { emit("spoken", "novoice"); return; }
            tts.stop();
            List<String> parts = new ArrayList<String>(); String s = t;
            while (s.length() > 3000) { int c = s.lastIndexOf(' ', 3000); if (c < 1) c = 3000; parts.add(s.substring(0, c)); s = s.substring(c); }
            parts.add(s);
            for (int i = 0; i < parts.size(); i++)
                if (tts.speak(parts.get(i), TextToSpeech.QUEUE_ADD, null, (i == parts.size() - 1 ? "end" : "p") + System.nanoTime()) != TextToSpeech.SUCCESS) { emit("spoken", "novoice"); return; }
        }}); }
        @JavascriptInterface public void updInstall() { installUpdate(); }
        @JavascriptInterface public boolean earOk() { return ear.ready; }
        @JavascriptInterface public void earGet() { net.execute(new Runnable() { public void run() {
            if (new File(earDir(), "ok").exists()) { loadEar(); return; }
            try { Ear.fetch(earDir(), new Ear.Progress() { public void pct(int p) { emit("ear", obj("pct", p)); } }); loadEar(); } catch (Exception e) { emit("ear", obj("err", String.valueOf(e.getMessage()))); }
        }}); }
        /** Une phrase de la réponse, dite pendant que la suite arrive. */
        @JavascriptInterface public void speakPart(final String t, final boolean first, final boolean last) { ui(new Runnable() { public void run() {
            if (first) { stopRec(); mute(false); if (ttsOk) tts.stop(); }
            if (!ttsOk) { if (last) emit("spoken", "novoice"); return; }
            String id = (last ? "end" : "p") + System.nanoTime();
            if (t.trim().isEmpty()) { if (last) tts.playSilentUtterance(1, TextToSpeech.QUEUE_ADD, id); }
            else tts.speak(t, TextToSpeech.QUEUE_ADD, null, id);
        }}); }
        /** Ouvre la connexion pendant que tu parles encore, pour gagner du temps. */
        @JavascriptInterface public void warm(final String host) {
            if (!HOSTS.contains(host) || System.currentTimeMillis() - warmed < 45000) return; warmed = System.currentTimeMillis();
            net.execute(new Runnable() { public void run() { try { HttpURLConnection c = (HttpURLConnection) new URL("https://" + host + "/").openConnection(); c.setConnectTimeout(5000); c.setReadTimeout(5000); c.getResponseCode(); InputStream in = c.getErrorStream() != null ? c.getErrorStream() : c.getInputStream(); byte[] b = new byte[4096]; while (in.read(b) > 0) {} in.close(); } catch (Exception e) {} } });
        }
        @JavascriptInterface public String linkCode() { return link.open(); }
        @JavascriptInterface public void linkClose() { link.code = null; }
        @JavascriptInterface public void linkForget() { net.execute(new Runnable() { public void run() { link.forget(); } }); }
        @JavascriptInterface public boolean linkPaired() { return sp.getString("_link", "").length() == 64; }
        @JavascriptInterface public String linkPc() { Link.Conn c = link.live; return c == null ? "" : c.pc; }
        @JavascriptInterface public void linkSend(final String j) { net.execute(new Runnable() { public void run() { if (!link.send(j)) emit("pcmsg", obj("t", "off")); } }); }
        @JavascriptInterface public String ip() {
            try { for (NetworkInterface ni : Collections.list(NetworkInterface.getNetworkInterfaces())) if (ni.isUp() && ni.getName().startsWith("wlan")) for (InetAddress a : Collections.list(ni.getInetAddresses())) if (a instanceof Inet4Address) return a.getHostAddress(); } catch (Exception e) {}
            return "";
        }
        @JavascriptInterface public void hush() { ui(new Runnable() { public void run() { if (tts != null) tts.stop(); } }); }
        @JavascriptInterface public String voicesFr() { JSONArray a = new JSONArray(); if (ttsOk) for (Voice v : voices()) a.put(v.getName()); return a.toString(); }
        @JavascriptInterface public int volume(int pct) {
            int max = am.getStreamMaxVolume(AudioManager.STREAM_MUSIC);
            if (pct >= 0) am.setStreamVolume(AudioManager.STREAM_MUSIC, Math.round(max * Math.min(100, pct) / 100f), AudioManager.FLAG_SHOW_UI);
            return Math.round(100f * am.getStreamVolume(AudioManager.STREAM_MUSIC) / max);
        }
        @JavascriptInterface public int battery() { return ((BatteryManager) getSystemService(BATTERY_SERVICE)).getIntProperty(BatteryManager.BATTERY_PROPERTY_CAPACITY); }
        @JavascriptInterface public boolean torch(boolean on) {
            try { CameraManager c = (CameraManager) getSystemService(CAMERA_SERVICE);
                for (String id : c.getCameraIdList()) if (Boolean.TRUE.equals(c.getCameraCharacteristics(id).get(CameraCharacteristics.FLASH_INFO_AVAILABLE))) { c.setTorchMode(id, on); return true; }
            } catch (Exception e) {} return false;
        }
        /** Ouvre une recherche dans l'appli si elle est installée, sinon dans le navigateur. */
        @JavascriptInterface public boolean view(String url, String pkg) {
            Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse(url));
            if (pkg.length() > 0) { i.setPackage(pkg); if (go(i)) return true; i.setPackage(null); }
            return go(i);
        }
        @JavascriptInterface public void openApp(String pkg) { Intent i = getPackageManager().getLaunchIntentForPackage(pkg); if (i != null) go(i); }
        @JavascriptInterface public boolean smsOk() { return checkSelfPermission(Manifest.permission.SEND_SMS) == 0; }
        @JavascriptInterface public void askSms() { requestPermissions(new String[]{Manifest.permission.SEND_SMS}, 7); }
        /** Envoie vraiment le SMS, seulement après ton « oui ». Marche aussi écran verrouillé. */
        @JavascriptInterface public void smsSend(String num, String text) {
            final String act = "be.math0235.nora.SMS" + System.nanoTime();
            try {
                android.telephony.SmsManager m = android.telephony.SmsManager.getDefault(); ArrayList<String> parts = m.divideMessage(text); final int[] left = {parts.size()}; final boolean[] over = {false}; ArrayList<android.app.PendingIntent> sent = new ArrayList<android.app.PendingIntent>();
                final BroadcastReceiver b = new BroadcastReceiver() { public void onReceive(Context c, Intent i) { if (over[0]) return; boolean ok = getResultCode() == RESULT_OK; if (ok && --left[0] > 0) return; over[0] = true; unregisterReceiver(this); emit("sms", ok ? "1" : "0"); } };
                registerReceiver(b, new IntentFilter(act), "be.math0235.nora.LINK", h);
                for (int i = 0; i < parts.size(); i++) sent.add(android.app.PendingIntent.getBroadcast(MainActivity.this, i, new Intent(act).setPackage(getPackageName()), android.app.PendingIntent.FLAG_ONE_SHOT));
                m.sendMultipartTextMessage(num, null, parts, sent, null);
                h.postDelayed(new Runnable() { public void run() { if (over[0]) return; over[0] = true; try { unregisterReceiver(b); } catch (Exception e) {} emit("sms", "?"); } }, 30000);
            } catch (Exception e) { emit("sms", "0"); }
        }
        /** Les mains : module à part, qui appuie sur les boutons des autres applis. */
        @JavascriptInterface public boolean handsOk() { try { getPackageManager().getPackageInfo("be.math0235.nora.mains", 0); return true; } catch (Exception e) { return false; } }
        @JavascriptInterface public void hands(final String t, String q) {
            sendOrderedBroadcast(new Intent().setComponent(new ComponentName("be.math0235.nora.mains", "be.math0235.nora.mains.Cmd")).putExtra("t", t).putExtra("q", q), LINK, new BroadcastReceiver() { public void onReceive(Context c, Intent i) { emit("hands", obj("t", t, "code", getResultCode())); } }, h, 0, null, null);
        }
        /** Ouvre l'appli SMS avec le message déjà écrit : c'est toi qui touches Envoyer. */
        @JavascriptInterface public boolean sms(String num, String text) { return go(new Intent(Intent.ACTION_SENDTO, Uri.parse("smsto:" + Uri.encode(num))).putExtra("sms_body", text)); }
        @JavascriptInterface public boolean dial(String num) { return go(new Intent(Intent.ACTION_DIAL, Uri.parse("tel:" + Uri.encode(num)))); }
        @JavascriptInterface public boolean alarm(int hh, int mm) {
            return go(new Intent(AlarmClock.ACTION_SET_ALARM).putExtra(AlarmClock.EXTRA_HOUR, hh).putExtra(AlarmClock.EXTRA_MINUTES, mm).putExtra(AlarmClock.EXTRA_MESSAGE, "Nora").putExtra(AlarmClock.EXTRA_SKIP_UI, true));
        }
        boolean go(Intent i) { try { startActivity(i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); return true; } catch (Exception e) { return false; } }
        /** Pendant l'installation des modules : dit à Nora PC sur quel port ce téléphone attend. Rien d'autre, pendant 5 minutes. */
        @JavascriptInterface public void adbWatch() { ui(new Runnable() { public void run() {
            final android.net.nsd.NsdManager m = (android.net.nsd.NsdManager) getSystemService(NSD_SERVICE); if (m == null || watching) return; watching = true;
            for (final String kind : new String[]{"pairing", "connect"}) try {
                final android.net.nsd.NsdManager.DiscoveryListener l = new android.net.nsd.NsdManager.DiscoveryListener() {
                    public void onServiceFound(final android.net.nsd.NsdServiceInfo s) { look(s, 0); }
                    void look(final android.net.nsd.NsdServiceInfo s, final int n) { try { m.resolveService(s, new android.net.nsd.NsdManager.ResolveListener() {
                        public void onServiceResolved(android.net.nsd.NsdServiceInfo r) { boolean me = false; try { me = r.getHost() != null && NetworkInterface.getByInetAddress(r.getHost()) != null; } catch (Exception e) {} if (me) emit("adb", obj("kind", kind, "name", r.getServiceName(), "port", r.getPort())); }
                        public void onResolveFailed(android.net.nsd.NsdServiceInfo x, int e) { if (n < 4) h.postDelayed(new Runnable() { public void run() { look(s, n + 1); } }, 700); } }); } catch (Exception e) {} }
                    public void onServiceLost(android.net.nsd.NsdServiceInfo s) {} public void onDiscoveryStarted(String t) {} public void onDiscoveryStopped(String t) {} public void onStartDiscoveryFailed(String t, int e) {} public void onStopDiscoveryFailed(String t, int e) {}
                };
                m.discoverServices("_adb-tls-" + kind + "._tcp", android.net.nsd.NsdManager.PROTOCOL_DNS_SD, l);
                h.postDelayed(new Runnable() { public void run() { watching = false; try { m.stopServiceDiscovery(l); } catch (Exception e) {} } }, 300000);
            } catch (Exception e) {}
        } }); }
        @JavascriptInterface public void modInstall(String which) { if ("hands".equals(which)) installModule("Nora-Mains.apk", "handSha"); else installModule("Nora-Messages.apk", "msgSha"); }
        @JavascriptInterface public boolean modHas(String which) { return has("hands".equals(which) ? "be.math0235.nora.mains" : MOD); }
        @JavascriptInterface public boolean handsOn() { String s = Settings.Secure.getString(getContentResolver(), "enabled_accessibility_services"); return s != null && s.contains("be.math0235.nora.mains/") && has("be.math0235.nora.mains"); }
        @JavascriptInterface public void modPage(String k) {
            if ("access".equals(k)) go(new Intent(Settings.ACTION_ACCESSIBILITY_SETTINGS)); else if ("notif".equals(k)) go(new Intent("android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS"));
            else go(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + ("info-hands".equals(k) ? "be.math0235.nora.mains" : MOD))));
        }
        /** Sans les mains : ouvre l'appli avec ton message, et le copie. C'est toi qui choisis la personne. */
        @JavascriptInterface public boolean share(String pkg, String text) { copy(text, false); if (go(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, text).setPackage(pkg))) return true; Intent i = getPackageManager().getLaunchIntentForPackage(pkg); return i != null && go(i); }
        @JavascriptInterface public boolean camOk() { return checkSelfPermission(Manifest.permission.CAMERA) == 0; }
        @JavascriptInterface public void askCam() { requestPermissions(new String[]{Manifest.permission.CAMERA}, 8); }
        @JavascriptInterface public void buzz() { try { ((Vibrator) getSystemService(VIBRATOR_SERVICE)).vibrate(60); } catch (Exception e) {} }
        @JavascriptInterface public void copy(final String t, final boolean secret) { ui(new Runnable() { public void run() { ClipData c = ClipData.newPlainText("Nora", t); if (secret && Build.VERSION.SDK_INT >= 33) try { PersistableBundle b = new PersistableBundle(); b.putInt("android.content.extra.IS_SENSITIVE", 1); ClipDescription.class.getMethod("setExtras", PersistableBundle.class).invoke(c.getDescription(), b); } catch (Exception e) {} ((ClipboardManager) getSystemService(CLIPBOARD_SERVICE)).setPrimaryClip(c); } }); }
        /** Demande à un site de liens raccourcis où il mène, sans ouvrir la page finale. */
        @JavascriptInterface public void unshort(final String url) { net.execute(new Runnable() { public void run() {
            String u = url; boolean ok = false;
            try { for (int n = 0; n < 5; n++) {
                String host = new URL(u).getHost().toLowerCase(Locale.ROOT).replaceFirst("^www\\.", ""); if (!SHORTS.contains(host)) { ok = true; break; }
                HttpURLConnection c = (HttpURLConnection) new URL(u.replaceFirst("^http:", "https:")).openConnection(); c.setInstanceFollowRedirects(false); c.setRequestMethod("HEAD"); c.setConnectTimeout(6000); c.setReadTimeout(6000); String l = c.getHeaderField("Location"); c.disconnect(); if (l == null) break; u = new URL(new URL(u), l).toString();
            } } catch (Exception e) {}
            emit("short", ok ? u : "");
        } }); }
        @JavascriptInterface public void remind(int id, String at, String text, boolean real) { Remind.set(MainActivity.this, id, Long.parseLong(at), text); }
        @JavascriptInterface public void unremind(int id) { Remind.cancel(MainActivity.this, id); }
        @JavascriptInterface public String version() { try { return getPackageManager().getPackageInfo(getPackageName(), 0).versionName; } catch (Exception e) { return "?"; } }
        @JavascriptInterface public void updCheck() { ui(new Runnable() { public void run() { checkUpdate(); } }); }
        @JavascriptInterface public boolean ringer(String k) { try { am.setRingerMode("ring".equals(k) ? AudioManager.RINGER_MODE_NORMAL : AudioManager.RINGER_MODE_VIBRATE); return true; } catch (Exception e) { return false; } }
        /** Ouvre une page de réglages d'Android, ou l'appareil photo. */
        @JavascriptInterface public boolean settings(String k) {
            if ("dev".equals(k)) { Bundle b = new Bundle(); b.putString(":settings:fragment_args_key", "toggle_adb_wireless"); return go(new Intent(Settings.ACTION_APPLICATION_DEVELOPMENT_SETTINGS).putExtra(":settings:fragment_args_key", "toggle_adb_wireless").putExtra(":settings:show_fragment_args", b)) || go(new Intent(Settings.ACTION_SETTINGS)); }
            if ("calls".equals(k)) return go(new Intent(Intent.ACTION_VIEW).setType("vnd.android.cursor.dir/calls")) || go(new Intent(Intent.ACTION_DIAL));
            if ("alarms".equals(k)) return go(new Intent(AlarmClock.ACTION_SHOW_ALARMS));
            String a = "camera".equals(k) ? MediaStore.INTENT_ACTION_STILL_IMAGE_CAMERA : "bluetooth".equals(k) ? Settings.ACTION_BLUETOOTH_SETTINGS : "wifi".equals(k) ? Settings.ACTION_WIFI_SETTINGS : k.contains("avion") ? Settings.ACTION_AIRPLANE_MODE_SETTINGS : "gps".equals(k) || "localisation".equals(k) ? Settings.ACTION_LOCATION_SOURCE_SETTINGS : "ecran".equals(k) || "luminosite".equals(k) ? Settings.ACTION_DISPLAY_SETTINGS : "son".equals(k) ? Settings.ACTION_SOUND_SETTINGS : "batterie".equals(k) ? Intent.ACTION_POWER_USAGE_SUMMARY : k.startsWith("appli") ? Settings.ACTION_APPLICATION_SETTINGS : "stockage".equals(k) ? Settings.ACTION_INTERNAL_STORAGE_SETTINGS : k.startsWith("partage") ? Settings.ACTION_WIRELESS_SETTINGS : Settings.ACTION_SETTINGS;
            return go(new Intent(a)) || go(new Intent(Settings.ACTION_SETTINGS));
        }
        @JavascriptInterface public void page(String which) {
            String u = "gemini".equals(which) ? "https://aistudio.google.com/apikey" : "claude".equals(which) ? "https://platform.claude.com/settings/keys" : "discorddev".equals(which) ? "https://discord.com/developers/applications" : null;
            if (u != null) go(new Intent(Intent.ACTION_VIEW, Uri.parse(u)));
        }
        @JavascriptInterface public void discordLogin(String clientId, String state, String verifier, final boolean inside) {
            String ch = "";
            try { ch = android.util.Base64.encodeToString(java.security.MessageDigest.getInstance("SHA-256").digest(verifier.getBytes("US-ASCII")), android.util.Base64.URL_SAFE | android.util.Base64.NO_PADDING | android.util.Base64.NO_WRAP); } catch (Exception e) {}
            final Uri u = Uri.parse("https://discord.com/oauth2/authorize").buildUpon().appendQueryParameter("client_id", clientId)
                .appendQueryParameter("response_type", "code").appendQueryParameter("code_challenge", ch).appendQueryParameter("code_challenge_method", "S256").appendQueryParameter("redirect_uri", "discord-" + clientId + ":/authorize/callback").appendQueryParameter("scope", "identify").appendQueryParameter("state", state).build();
            ui(new Runnable() { public void run() {
                if (inside) { scTry++; web.setVisibility(View.INVISIBLE); player.setVisibility(View.GONE); stopRec(); mute(false); sc.loadUrl(u.toString()); return; }
                // onglet ouvert par Nora : le navigateur a le droit d'y revenir tout seul
                Bundle b = new Bundle(); b.putBinder("android.support.customtabs.extra.SESSION", null);
                try { startActivity(new Intent(Intent.ACTION_VIEW, u).putExtras(b)); } catch (Exception e) { emit("discord", ""); }
            }});
        }
        @JavascriptInterface public void notifAccess() { go(new Intent("android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS")); }
        @JavascriptInterface public void appInfo() { go(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + getPackageName()))); }
        @JavascriptInterface public boolean hasMsgs() { try { getPackageManager().getPackageInfo(MOD, 0); return notifOk(); } catch (Exception e) { return false; } }
        @JavascriptInterface public void msgSettings(final String j) { ui(new Runnable() { public void run() { try { JSONObject o = new JSONObject(j); Intent i = new Intent().putExtra("t", "settings"); Iterator<String> k = o.keys(); while (k.hasNext()) { String x = k.next(); i.putExtra(x, o.getString(x)); } module(i); } catch (JSONException e) {} } }); }
        /** Ouvre la page Android où tu autorises Nora à ouvrir des applis quand elle n'est pas à l'écran. */
        @JavascriptInterface public void askBg() { go(new Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION, Uri.parse("package:" + getPackageName()))); }
        @JavascriptInterface public boolean canBg() { return Settings.canDrawOverlays(MainActivity.this); }
        @JavascriptInterface public boolean locked() { return ((android.app.KeyguardManager) getSystemService(KEYGUARD_SERVICE)).isKeyguardLocked(); }
        /** Toutes les applis et tous les jeux du téléphone. */
        @JavascriptInterface public String apps() {
            JSONArray a = new JSONArray(); for (ResolveInfo r : getPackageManager().queryIntentActivities(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER), 0)) a.put(obj("pkg", r.activityInfo.packageName, "label", r.loadLabel(getPackageManager()).toString())); return a.toString();
        }
        @JavascriptInterface public boolean notifOk() { String s = Settings.Secure.getString(getContentResolver(), "enabled_notification_listeners"); return s != null && s.contains(MOD + "/"); }
        @JavascriptInterface public String messages() { return new JSONArray(msgs.values()).toString(); }
        @JavascriptInterface public void reply(final String key, final String text) { ui(new Runnable() { public void run() {
            sendOrderedBroadcast(new Intent("be.math0235.nora.CMD").setComponent(new ComponentName(MOD, MOD + ".Cmd")).putExtra("t", "reply").putExtra("key", key).putExtra("text", text), LINK, new BroadcastReceiver() { public void onReceive(Context c, Intent i) { emit("replied", getResultCode() == 1 ? "1" : "0"); } }, h, 0, null, null);
        }}); }

        @JavascriptInterface public void scSearch(final String q) { ui(new Runnable() { public void run() {
            try { deep = false; scLoad("https://soundcloud.com/search/sounds?q=" + URLEncoder.encode(q, "UTF-8").replace("+", "%20")); } catch (Exception e) {} }}); }
        @JavascriptInterface public void scLikes(final String user) { if (user.matches("[A-Za-z0-9_-]{1,60}")) ui(new Runnable() { public void run() { deep = true; scLoad("https://soundcloud.com/" + user + "/likes"); } }); }
        @JavascriptInterface public void scLogin() { ui(new Runnable() { public void run() { openLogin(); } }); }
        @JavascriptInterface public boolean scOk() { return scLogged(); }
        @JavascriptInterface public void scPlay(final String url) { ui(new Runnable() { public void run() {
            try {
                InputStream in = getAssets().open("player.html"); byte[] b = new byte[in.available()]; new DataInputStream(in).readFully(b); in.close();
                playing = true; player.setVisibility(View.VISIBLE);
                player.loadDataWithBaseURL("https://nora.app/", new String(b, "UTF-8").replace("__TRACK__", URLEncoder.encode(url, "UTF-8")), "text/html", "UTF-8", null);
            } catch (Exception e) { emit("player", obj("ev", "error")); }
        }}); }
        @JavascriptInterface public void scCmd(final String c) { ui(new Runnable() { public void run() {
            if (c.equals("close")) { playing = false; player.loadUrl("about:blank"); player.setVisibility(View.GONE); }
            else if (c.equals("play") || c.equals("pause")) player.evaluateJavascript("window.w&&w." + c + "()", null);
        }}); }

        /** Réveille la PlayStation. */
        @JavascriptInterface public void psWake(final boolean ps5, final String key, final String ip) { net.execute(new Runnable() { public void run() {
            String r = "none";
            try {
                Set<InetAddress> to = new LinkedHashSet<InetAddress>(); if (ip.matches("[0-9.]{7,15}")) to.add(InetAddress.getByName(ip)); to.add(InetAddress.getByName("255.255.255.255"));
                for (NetworkInterface ni : Collections.list(NetworkInterface.getNetworkInterfaces())) if (ni.isUp() && !ni.isLoopback()) for (InterfaceAddress ia : ni.getInterfaceAddresses()) if (ia.getBroadcast() != null) to.add(ia.getBroadcast());
                r = Play.run(ps5, key, to, ps5 ? 9302 : 987, 35);
            } catch (Exception e) {}
            emit("ps", r);
        }}); }

        /** Réveille le PC : "paquet magique" Wake-on-LAN sur le wifi. */
        @JavascriptInterface public void wake(final String mac) { net.execute(new Runnable() { public void run() {
            boolean ok = false;
            try {
                String x = mac.replaceAll("[^0-9A-Fa-f]", ""); if (x.length() != 12) throw new IOException();
                byte[] p = new byte[102]; Arrays.fill(p, 0, 6, (byte) 255);
                for (int i = 6; i < 102; i++) p[i] = (byte) Integer.parseInt(x.substring((i % 6) * 2, (i % 6) * 2 + 2), 16);
                Set<InetAddress> to = new HashSet<InetAddress>(); to.add(InetAddress.getByName("255.255.255.255"));
                for (NetworkInterface ni : Collections.list(NetworkInterface.getNetworkInterfaces()))
                    if (ni.isUp() && !ni.isLoopback()) for (InterfaceAddress ia : ni.getInterfaceAddresses()) if (ia.getBroadcast() != null) to.add(ia.getBroadcast());
                DatagramSocket s = new DatagramSocket(); s.setBroadcast(true);
                for (int n = 0; n < 12; n++) {   // répété pendant 12 s : une carte réseau en veille rate parfois les premiers
                    for (InetAddress a : to) for (int port : new int[]{9, 7}) try { s.send(new DatagramPacket(p, 102, a, port)); ok = true; } catch (IOException e) {}
                    if (n == 0) emit("wol", ok ? "1" : "0");
                    if (!ok) { s.close(); return; }
                    Thread.sleep(1000);
                }
                s.close(); return;
            } catch (Exception e) {}
            if (!ok) emit("wol", "0");
        }}); }

        @JavascriptInterface public void http(final String id, final String method, final String url, final String headers, final String body) { net.execute(new Runnable() { public void run() {
            int code = 0; String out = "";
            try {
                URL u = new URL(url);
                if (!"https".equals(u.getProtocol()) || !HOSTS.contains(u.getHost())) throw new IOException("host");
                HttpURLConnection c = (HttpURLConnection) u.openConnection();
                c.setInstanceFollowRedirects(false); c.setConnectTimeout(12000); c.setReadTimeout(25000); c.setRequestMethod(method);
                JSONObject hd = new JSONObject(headers); Iterator<String> it = hd.keys();
                while (it.hasNext()) { String k = it.next(); c.setRequestProperty(k, hd.getString(k)); }
                if (body != null && body.length() > 0) { c.setDoOutput(true); OutputStream o = c.getOutputStream(); o.write(body.getBytes("UTF-8")); o.close(); }
                code = c.getResponseCode();
                if (code == 200 && headers.contains("text/event-stream")) {
                    BufferedReader br = new BufferedReader(new InputStreamReader(c.getInputStream(), "UTF-8")); String ln;
                    while ((ln = br.readLine()) != null) if (ln.startsWith("data:")) emit("chunk", obj("id", id, "d", ln.substring(5)));
                    br.close(); emit("http", obj("id", id, "code", 200, "body", "")); return;
                }
                InputStream in = code < 400 ? c.getInputStream() : c.getErrorStream();
                if (in != null) { ByteArrayOutputStream bo = new ByteArrayOutputStream(); byte[] bf = new byte[8192]; int n; while ((n = in.read(bf)) > 0) bo.write(bf, 0, n); out = bo.toString("UTF-8"); in.close(); }
            } catch (Exception e) { code = 0; }
            emit("http", obj("id", id, "code", code, "body", out));
        }}); }
    }
}
