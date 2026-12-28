# -*- coding: utf-8 -*-
"""Nora pour PC : réglages, lien chiffré avec le téléphone, commandes du PC. Fait par math_0235."""
import ast, base64, ctypes, difflib, glob, hashlib, hmac, io, json, os, queue, re, secrets, shutil, socket, struct, subprocess, sys, threading, time, unicodedata, uuid, urllib.error, urllib.parse, urllib.request, webbrowser, zipfile

CODE, NAME = 37, "5.1"
LOGO = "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"
UPDATE = "https://raw.githubusercontent.com/matheo7-frz/Nora/main/dist/"
DISCORD_ID = "1586851358617636917"
REDIRECT = "discord-%s:/authorize/callback" % DISCORD_ID
WIN = os.name == "nt"
DIR = os.path.join(os.environ.get("APPDATA") or os.path.expanduser("~/.config"), "Nora")
FILE = os.path.join(DIR, "nora.dat")
PORT, FIND, SOLO = 47630, 47631, 47632
UA = {"User-Agent": "Nora (app perso, 2.0)"}

# ---------- sauvegarde, protégée par ta session Windows ----------
class Blob(ctypes.Structure):
    _fields_ = [("n", ctypes.c_uint32), ("p", ctypes.POINTER(ctypes.c_char))]
def dpapi(data, lock):
    if not WIN: return data
    buf = ctypes.create_string_buffer(data, len(data)); a, b = Blob(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char))), Blob()
    f = ctypes.windll.crypt32.CryptProtectData if lock else ctypes.windll.crypt32.CryptUnprotectData
    if not f(ctypes.byref(a), None, None, None, None, 1, ctypes.byref(b)): raise OSError("protection")
    out = ctypes.string_at(b.p, b.n); ctypes.windll.kernel32.LocalFree(ctypes.cast(b.p, ctypes.c_void_p)); return out
def load():
    try: return json.loads(dpapi(open(FILE, "rb").read(), False).decode())
    except Exception: return {}
def save():
    os.makedirs(DIR, exist_ok=True)
    with open(FILE + ".tmp", "wb") as f: f.write(dpapi(json.dumps(cfg).encode(), True))
    os.replace(FILE + ".tmp", FILE)
cfg = load(); cfg.setdefault("set", {})

# ---------- lien chiffré avec le téléphone ----------
def mac(k, *d):
    h = hmac.new(k, digestmod=hashlib.sha256)
    for x in d: h.update(x)
    return h.digest()
def num(n): return struct.pack(">Q", n)
def mix(k, c, d): return bytes(a ^ b for i in range(0, len(d), 32) for a, b in zip(d[i:i + 32], mac(k, num(c), num(i // 32))))

class Refused(Exception): pass
class Link:
    def __init__(self, ip, code=None):
        self.lock = threading.Lock(); self.s = socket.create_connection((ip, PORT), 5); self.s.settimeout(20); self.f = self.s.makefile("rb")
        hello = self.line().split()
        if hello[0] != "NORA1": raise Refused("ce n'est pas Nora")
        salt, nonce = bytes.fromhex(hello[1]), secrets.token_bytes(16)
        base = hashlib.pbkdf2_hmac("sha256", code.encode(), salt, 60000) if code else bytes.fromhex(cfg["key"])
        m = mac(base, salt, nonce); self.s.sendall(("%s %s %s\n" % ("pair" if code else "key", nonce.hex(), mac(m, b"pc").hex())).encode())
        r = self.line().split()
        if r[0] == "ferme": raise Refused("Sur le téléphone, ouvre Nora et touche Relier le PC, en haut.")
        if r[0] != "ok" or not hmac.compare_digest(r[1], mac(m, b"tel").hex()): raise Refused("Le code n'est pas bon." if code else "relier")
        self.ie, self.im, self.oe, self.om = (mac(m, x) for x in (b"te", b"tm", b"pe", b"pm")); self.ic = self.oc = 0
        self.send(socket.gethostname()[:40] or "PC")
        if code:
            k = self.read()
            if not k.startswith("key "): raise Refused("réponse inattendue")
            cfg["key"] = k[4:]; cfg["ip"] = ip; save(); self.send("saved")
        cfg["ip"] = ip; self.ip = ip
    def line(self):
        l = self.f.readline(400000)
        if not l.endswith(b"\n"): raise ConnectionError("coupé")
        return l.decode().strip()
    def send(self, t):
        with self.lock:
            ct = mix(self.oe, self.oc, t.encode()); self.s.sendall((ct.hex() + " " + mac(self.om, num(self.oc), ct).hex() + "\n").encode()); self.oc += 1
    def read(self):
        a, b = self.line().split(" "); ct = bytes.fromhex(a)
        if not hmac.compare_digest(mac(self.im, num(self.ic), ct), bytes.fromhex(b)): raise ConnectionError("sceau")
        t = mix(self.ie, self.ic, ct).decode(); self.ic += 1; return t
    def close(self):
        try: self.s.shutdown(2)
        except OSError: pass
        self.s.close()

def find():
    """Cherche le téléphone sur le réseau de la maison."""
    out = [cfg["ip"]] if cfg.get("ip") else []
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1); s.settimeout(.4)
    to = {"255.255.255.255"}
    try:
        for a in socket.gethostbyname_ex(socket.gethostname())[2]:
            if not a.startswith("127."): to.add(a.rsplit(".", 1)[0] + ".255")
    except OSError: pass
    for _ in range(3):
        for a in to:
            try: s.sendto(b"NORA?", (a, FIND))
            except OSError: pass
        try:
            while True:
                d, w = s.recvfrom(64)
                if d == b"NORA!" and w[0] not in out: out.insert(0, w[0])
        except OSError: pass
        if len(out) > 1 or (out and not cfg.get("ip")): break
    s.close(); return out

ev = queue.Queue(); link = None; wake_loop = threading.Event()
def loop():
    global link
    while True:
        if not cfg.get("key"): ev.put(("state", "new")); wake_loop.wait(); wake_loop.clear(); continue
        for ip in find():
            try:
                l = Link(ip); link = l; ev.put(("state", "on")); my_mac(l)
                if cfg.get("todo"): push()
                threading.Thread(target=ping, args=(l,), daemon=True).start(); threading.Thread(target=send_games, args=(l,), daemon=True).start(); l.s.settimeout(50)
                while True:
                    t = l.read()
                    if t != "pong": got(json.loads(t))
            except Refused as e:
                if str(e) == "relier": cfg.pop("key", None); save(); break
            except Exception: pass
            finally:
                if link: link.close()
                link = None
        ev.put(("state", "off")); wake_loop.wait(4); wake_loop.clear()
def ping(l):
    while link is l:
        try: l.send("ping")
        except Exception: l.close(); return
        time.sleep(12)
def tell(o):
    try: link.send(json.dumps(o)); return True
    except Exception: return False
def push():
    if tell({"t": "settings", "v": cfg["set"]}): return True
    cfg["todo"] = True; save(); return False
def got(d):
    if d.get("t") == "settings":
        if not cfg.get("todo"): cfg["set"] = {k: v for k, v in d["v"].items() if isinstance(v, str)}; save()
        cfg["voices"] = d.get("voices") or []; ev.put(("mod", (d.get("module"), d.get("bg")))); ev.put(("fill", d.get("todo") or []))
    elif d.get("t") == "saved": cfg.pop("todo", None); save(); ev.put(("note", "C'est envoyé sur ton téléphone."))
    elif d.get("t") == "halt": turn[0] += 1
    elif d.get("t") == "fails" and isinstance(d.get("l"), list):
        for x in d["l"][:40]:
            if isinstance(x, dict): failed("tél", str(x.get("q", ""))[:200], str(x.get("a", ""))[:200], x.get("at"))
    elif d.get("t") == "adb" and d.get("kind") in ("pairing", "connect") and str(d.get("port", "")).isdigit(): seen_adb[d["kind"]] = (str(d.get("name", ""))[:80], int(d["port"]), time.time())
    elif d.get("t") == "cmd": ev.put(("cmd", d))
    elif d.get("t") == "miss": ev.put(("miss", str(d.get("name", ""))[:60]))
    elif d.get("t") == "said": ev.put(("said", str(d.get("text", ""))))
def my_mac(l):
    """Trouve l'adresse de la carte réseau, pour que Nora puisse allumer le PC."""
    if not WIN: return
    try:
        ip = struct.unpack("<L", socket.inet_aton(l.s.getsockname()[0]))[0]; b = (ctypes.c_ubyte * 6)(); n = ctypes.c_ulong(6)
        if ctypes.windll.iphlpapi.SendARP(ip, 0, ctypes.byref(b), ctypes.byref(n)) == 0 and any(b):
            m = "-".join("%02X" % x for x in b)
            if cfg["set"].get("mac") != m: cfg["set"]["mac"] = m; save(); tell({"t": "settings", "v": {"mac": m}})
    except Exception: pass

# ---------- ce que Nora fait sur le PC ----------
def flat(s): return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()))
SITES = {'netflix': 'https://www.netflix.com', 'youtube': 'https://www.youtube.com', 'twitch': 'https://www.twitch.tv', 'kick': 'https://kick.com', 'tiktok': 'https://www.tiktok.com', 'soundcloud': 'https://soundcloud.com', 'google': 'https://www.google.com', 'gmail': 'https://mail.google.com', 'facebook': 'https://www.facebook.com', 'instagram': 'https://www.instagram.com', 'snapchat': 'https://web.snapchat.com', 'discord': 'https://discord.com/app', 'github': 'https://github.com', 'amazon': 'https://www.amazon.com.be', 'disney': 'https://www.disneyplus.com', 'disneyplus': 'https://www.disneyplus.com', 'primevideo': 'https://www.primevideo.com', 'spotify': 'https://open.spotify.com', 'whatsapp': 'https://web.whatsapp.com', 'twitter': 'https://x.com', 'reddit': 'https://www.reddit.com', 'wikipedia': 'https://fr.wikipedia.org', 'chatgpt': 'https://chatgpt.com', 'claude': 'https://claude.ai', 'vinted': 'https://www.vinted.be', 'ebay': 'https://www.ebay.be', 'crunchyroll': 'https://www.crunchyroll.com', 'steam': 'https://store.steampowered.com', 'epicgames': 'https://store.epicgames.com', 'curseforge': 'https://www.curseforge.com', 'roblox': 'https://www.roblox.com'}
def games():
    """Tous les jeux et applis du PC : Epic, Steam, menu Démarrer, Bureau, applis Windows."""
    g = {}
    def add(n, go):
        n = re.sub(r"[®™©]", "", n or "").strip()
        if n and not re.search(r"(?i)uninstall|désinstall|redistribut|readme|website|site web", n): g.setdefault(flat(n), (n, go))
    pd = os.environ.get("PROGRAMDATA", "")
    for p in glob.glob(os.path.join(pd, "Epic", "EpicGamesLauncher", "Data", "Manifests", "*.item")):
        try:
            j = json.load(open(p, encoding="utf-8"))
            if j.get("DisplayName") and j.get("AppName"): add(j["DisplayName"], "com.epicgames.launcher://apps/%s?action=launch&silent=true" % urllib.parse.quote(":".join(x for x in (j.get("CatalogNamespace"), j.get("CatalogItemId"), j["AppName"]) if x), safe=""))
        except Exception: pass
    for lib in steam_libs():
        for p in glob.glob(os.path.join(lib, "steamapps", "appmanifest_*.acf")):
            try:
                t = open(p, encoding="utf-8", errors="ignore").read(); add(re.search(r'"name"\s+"([^"]+)"', t).group(1), "steam://rungameid/" + re.search(r'"appid"\s+"(\d+)"', t).group(1))
            except Exception: pass
    known = [v[0] for v in g.values()]
    home = os.path.expanduser("~"); desk = [os.path.join(home, "Desktop"), os.path.join(os.environ.get("PUBLIC", ""), "Desktop")] + [os.path.join(o, d) for o in {os.environ.get("OneDrive", ""), os.path.join(home, "OneDrive")} if o for d in ("Bureau", "Desktop")]
    for base in desk:
        for p in glob.glob(os.path.join(base, "*.*")):
            if p.lower().endswith((".lnk", ".url")): add(os.path.splitext(os.path.basename(p))[0], p)
    for b in (os.environ.get("APPDATA", ""), pd):
        for p in glob.glob(os.path.join(b, "Microsoft", "Windows", "Start Menu", "Programs", "**", "*.*"), recursive=True) if b else []:
            if p.lower().endswith((".lnk", ".url")): add(os.path.splitext(os.path.basename(p))[0], p)
    if WIN:
        try:
            o = subprocess.run(["powershell", "-NoProfile", "-Command", "[Console]::OutputEncoding=[Text.Encoding]::UTF8; Get-StartApps | ConvertTo-Json -Compress"], capture_output=True, timeout=25, creationflags=0x08000000).stdout.decode("utf-8", "ignore")
            for x in json.loads(o): add(x["Name"], "shell:AppsFolder\\" + x["AppID"])
        except Exception: pass
    names = known + [v[0] for v in g.values() if v[0] not in known]
    exe = {}; end = time.time() + 25; bad = re.compile(r"(?i)unins|setup|install|update|crash|helper|redist|report|service|vc_|dxweb|elevat|cefsub|notification|unitycrash|launcherpatcher")
    skip = {"windows", "$recycle.bin", "winsxs", "node_modules", "temp", "tmp", "common files", "windowsapps", "windows defender", "windows kits", "dotnet", "__pycache__", ".git"}
    roots = [(d, 3) for d in desk] + [(os.path.join(home, d), 4) for d in ("Downloads", "Documents", "Games", "Jeux")] + [(os.path.join(os.environ.get("LOCALAPPDATA") or "?", "Programs"), 3)] + [(os.environ.get(v) or "?", 4) for v in ("ProgramFiles", "ProgramFiles(x86)")]
    if WIN: roots += [("%s:\\" % c, 4) for c in "DEFGHIJ" if ctypes.windll.kernel32.GetDriveTypeW("%s:\\" % c) == 3] + [("C:\\" + d, 4) for d in ("Games", "Jeux", "Riot Games", "GOG Games", "XboxGames")]
    for root, deep in roots + [(d, 4) for d in os.environ.get("EXE_TEST", "").split(";") if d]:
        base = root.rstrip("\\/").count(os.sep)
        for d, ds, fs in os.walk(root) if os.path.isdir(root) else []:
            if time.time() > end or len(exe) > 4000: break
            if d.rstrip("\\/").count(os.sep) - base >= deep: ds[:] = []
            ds[:] = [x for x in ds if x.lower() not in skip and not x.startswith(".")]
            for f in fs:
                n, x = os.path.splitext(f)
                if x.lower() in (".exe", ".bat", ".jar", ".pyw") and not bad.search(n):
                    exe.setdefault(flat(n), (n, os.path.join(d, f)))
                    if x.lower() == ".exe" and flat(n) in ("game", "launcher", "start", "main", "app"): exe.setdefault(flat(os.path.basename(d)), (os.path.basename(d), os.path.join(d, f)))
    return g, names, exe
def steam_libs():
    if not WIN: root = os.environ.get("STEAM_TEST", "")
    else:
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam") as k: root = winreg.QueryValueEx(k, "SteamPath")[0]
        except OSError: root = ""
    if not root: return []
    out = {os.path.normcase(os.path.normpath(root)): root}
    try:
        for p in re.findall(r'"path"\s+"([^"]+)"', open(os.path.join(root, "steamapps", "libraryfolders.vdf"), encoding="utf-8", errors="ignore").read()):
            p = p.replace("\\\\", "\\"); out.setdefault(os.path.normcase(os.path.normpath(p)), p)
    except OSError: pass
    return list(out.values())
found = [None, 0]
def catalog(fresh=False):
    if fresh or not found[0] or time.time() - found[1] > 600: found[0], found[1] = games(), time.time()
    return found[0]
def best(q, names, near=True):
    if q in names: return q
    if len(q) < 3: return None
    c = [n for n in names if n.startswith(q)] or [n for n in names if len(q) > 3 and q in n]
    if c: return min(c, key=len)
    if not near: return None
    s, n = max(((difflib.SequenceMatcher(None, sound(q), sound(n)).ratio(), n) for n in names), default=(0, ""))
    return n if s >= .75 else None
def sound(s):
    """Compare les noms à l'oreille : « fixera » ressemble à « Flixora »."""
    for a, b in (("ph", "f"), ("qu", "k"), ("ck", "k"), ("c", "k"), ("q", "k"), ("y", "i"), ("z", "s"), ("eau", "o"), ("au", "o"), ("h", "")): s = s.replace(a, b)
    return re.sub(r"(.)\1", r"\1", s)
def learned(name):
    """Les noms appris dans « Noms à reconnaître »."""
    for l in (cfg["set"].get("alias") or "").splitlines():
        a, _, b = l.partition("=")
        if b.strip() and (flat(a) == flat(name) or difflib.SequenceMatcher(None, sound(flat(a)), sound(flat(name))).ratio() >= .88): return b.strip()
    return ""
# les applis de Windows, avec les noms qu'on leur donne en français
WINAPPS = {"notepad.exe": ("Bloc-notes", "blocnotes blocnote notepad notes"), "calc.exe": ("la Calculatrice", "calculatrice calculette calculator calc"), "mspaint.exe": ("Paint", "paint"), "explorer.exe": ("l'Explorateur", "explorateur explorateurdefichiers mesfichiers fichiers explorer"), "taskmgr.exe": ("le Gestionnaire des tâches", "gestionnairedestaches gestionnairedetaches"), "cmd.exe": ("l'Invite de commandes", "invitedecommandes invitedecommande cmd terminal"), "powershell.exe": ("PowerShell", "powershell"), "ms-settings:": ("les Paramètres", "parametres reglages parametreswindows"), "control.exe": ("le Panneau de configuration", "panneaudeconfiguration"), "snippingtool.exe": ("l'Outil Capture", "outilcapture outildecapture capturedecran"), "osk.exe": ("le Clavier visuel", "clavier claviervisuel"), "ms-windows-store:": ("le Microsoft Store", "store microsoftstore"), "microsoft.windows.camera:": ("la Caméra", "camera webcam"), "ms-clock:": ("l'Horloge", "horloge")}
def winapp(q):
    q = re.sub(r"^(l|le|la|les|un|une|mon|ma)(?=(%s)$)" % "|".join(x for _, w in WINAPPS.values() for x in w.split()), "", q)
    return next(((n, e) for e, (n, w) in WINAPPS.items() if q in w.split()), None)
def open_app(name, near=True):
    q = flat(name)
    if not q: return "Je n'ai pas compris quoi ouvrir."
    if not learned(name) and winapp(q):
        n, e = winapp(q)
        try: os.startfile(e); return "J'ouvre %s sur ton PC." % n
        except OSError: pass   # pas là : on cherche normalement
    al = learned(name)
    if al and os.path.exists(al):
        try: os.startfile(al); return "Je lance %s sur ton PC." % name
        except OSError: return "Windows n'a pas voulu lancer %s." % name
    if al: name = al; q = flat(al)
    hit = None
    for fresh in (False, True):
        g, _, exe = catalog(fresh); k = best(q, g, False); e = None if k else best(q, exe, False)
        hit = g[k] if k else exe[e] if e else None
        if not hit and q in SITES: break
        if not hit and near: k = best(q, g) or best(q, exe); hit = (g.get(k) or exe.get(k)) if k else None
        if hit or time.time() - found[1] < 5: break
    if hit:
        n, go = hit
        try:
            if go.startswith("shell:"): subprocess.Popen(["explorer.exe", go])
            else: os.startfile(go)
            return "Je lance %s sur ton PC." % n
        except OSError: return "Windows n'a pas voulu lancer %s." % n
    if q in SITES: webbrowser.open(SITES[q]); return "J'ouvre %s sur ton PC." % name
    return "Je ne trouve pas %s sur ton PC." % name
def close_app(name):
    """Ferme la fenêtre proprement, comme un clic sur la croix : rien n'est tué de force."""
    q = flat(name); u = ctypes.windll.user32; hit = []
    if len(q) < 3: return "Je n'ai pas compris quoi fermer."
    @ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
    def each(h, _):
        if u.IsWindowVisible(ctypes.c_void_p(h)):
            b = ctypes.create_unicode_buffer(300); u.GetWindowTextW(ctypes.c_void_p(h), b, 300)
            if q in flat(b.value) and b.value != "Nora": hit.append(h)
        return True
    u.EnumWindows(each, None)
    for h in hit: u.PostMessageW(ctypes.c_void_p(h), 0x10, None, None)
    return "Je ferme %s." % name if hit else "%s n'est pas ouvert sur ton PC." % name
def key(vk, n=1):
    for _ in range(n): ctypes.windll.user32.keybd_event(vk, 0, 0, 0); ctypes.windll.user32.keybd_event(vk, 0, 2, 0)
# ---------- les mains sur le PC : l'interface d'accessibilité officielle de Windows ----------
class GUID(ctypes.Structure): _fields_ = [("a", ctypes.c_uint32), ("b", ctypes.c_uint16), ("c", ctypes.c_uint16), ("d", ctypes.c_ubyte * 8)]
class RECT(ctypes.Structure): _fields_ = [("l", ctypes.c_long), ("t", ctypes.c_long), ("r", ctypes.c_long), ("b", ctypes.c_long)]
def guid(s): b = uuid.UUID(s).bytes_le; return GUID.from_buffer_copy(b)
def com(p, n, *a):
    """Appelle la fonction numéro n d'un objet Windows."""
    f = ctypes.cast(ctypes.cast(p, ctypes.POINTER(ctypes.c_void_p))[0], ctypes.POINTER(ctypes.c_void_p))[n]
    return ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, *[type(x) if isinstance(x, ctypes._SimpleCData) else ctypes.c_void_p for x in a])(f)(p, *a)
def words(s): return " ".join(re.findall(r"[a-z0-9+]+", unicodedata.normalize("NFD", (s or "").lower()).encode("ascii", "ignore").decode()))
def fits(want, have):
    want, have = words(want), words(have)
    if not want or not have or len(have) > 120: return 0
    return 4 if want == have else 3 if have.startswith(want + " ") else 2 if " " + want + " " in " " + have + " " else 0
NOPAY = r"\b(payer|paye|paiement|acheter|achat|commander|virement|virer|pay|buy|purchase|mot de passe|password)\b"
NOWIN = r"\b(banque|bank|belfius|bnp|ing|kbc|cbc|argenta|crelan|beobank|revolut|paypal|payconiq|itsme|bitwarden|1password|keepass|paiement|checkout|controle de compte|securite windows)\b"
KEYS = {"entree": 0x0D, "enter": 0x0D, "echap": 0x1B, "echappe": 0x1B, "espace": 0x20, "tab": 0x09, "tabulation": 0x09, "haut": 0x26, "bas": 0x28, "gauche": 0x25, "droite": 0x27, "f5": 0x74, "f11": 0x7A}
turn = [0]
def press(a):
    try: d = json.loads(a); q, mv = str(d.get("q") or "")[:80], str(d.get("move") or "")
    except (ValueError, AttributeError): return "Je n'ai pas compris."
    u = ctypes.windll.user32; u.GetForegroundWindow.restype = ctypes.c_void_p; w = u.GetForegroundWindow()
    b = ctypes.create_unicode_buffer(300); u.GetWindowTextW(ctypes.c_void_p(w), b, 300)
    if not w: return "Je ne vois pas de fenêtre ouverte."
    if mv == "halt": turn[0] += 1; return "D'accord."
    if re.search(NOWIN, words(b.value)) or re.search(NOPAY, words(q)): return "Ici, je n'appuie pas : c'est un endroit sensible."
    if mv == "shot": chord(0x5B, 0x2C); return "Capture faite. Elle est dans Images, Captures d'écran."
    if mv == "recents": chord(0x5B, 0x09); return "C'est fait."
    if mv in ("up", "down"): key(0x21 if mv == "up" else 0x22); return "C'est fait."
    if mv == "back": u.keybd_event(0x12, 0, 0, 0); key(0x25); u.keybd_event(0x12, 0, 2, 0); return "C'est fait."
    if mv == "home": u.keybd_event(0x5B, 0, 0, 0); key(0x44); u.keybd_event(0x5B, 0, 2, 0); return "C'est fait."
    if words(q) in KEYS: key(KEYS[words(q)]); return "C'est fait."
    return tap(w, lambda n, k: fits(q, n), "Je ne vois pas de bouton « %s » dans la fenêtre ouverte." % q)
def tap(w, rate, miss):
    """Cherche dans la fenêtre w le bouton que rate() préfère, puis clique dessus."""
    u = ctypes.windll.user32; o = ctypes.windll.ole32; o.CoInitializeEx(None, 0); held = []
    def got_(p): held.append(p); return p
    try:
        au = ctypes.c_void_p()
        if o.CoCreateInstance(ctypes.byref(guid("ff48dba4-60ef-4201-aa87-54103eef594e")), None, 1, ctypes.byref(guid("30cbe57d-d9d0-452a-ab13-7ac5ac4825ee")), ctypes.byref(au)) or not au: return "Windows ne me laisse pas voir les boutons."
        got_(au); best, top = None, 0
        for go in range(2):   # les navigateurs ne montrent leurs boutons qu'à la deuxième demande
            root, cond, arr, n = ctypes.c_void_p(), ctypes.c_void_p(), ctypes.c_void_p(), ctypes.c_int()
            if com(au, 6, ctypes.c_void_p(w), ctypes.byref(root)) or not root: break
            got_(root); com(au, 18, ctypes.byref(cond)); got_(cond)
            if com(root, 6, ctypes.c_int(4), cond, ctypes.byref(arr)) or not arr: break
            got_(arr); com(arr, 3, ctypes.byref(n))
            for i in range(min(n.value, 5000)):
                e = ctypes.c_void_p()
                if com(arr, 4, ctypes.c_int(i), ctypes.byref(e)) or not e: continue
                got_(e); s = ctypes.c_void_p(); com(e, 23, ctypes.byref(s))
                if not s: continue
                name = ctypes.wstring_at(s); ctypes.windll.oleaut32.SysFreeString(s); kind = ctypes.c_int(); com(e, 21, ctypes.byref(kind)); f = rate(name, kind.value)
                if not f: continue
                on, off, r = ctypes.c_int(), ctypes.c_int(), RECT()
                com(e, 28, ctypes.byref(on)); com(e, 38, ctypes.byref(off)); com(e, 43, ctypes.byref(r))
                if not on.value or off.value or r.r - r.l < 2 or r.b - r.t < 2 or kind.value == 50004: continue   # 50004 : zone de texte
                f = f * 2 + (kind.value in (50000, 50002, 50005, 50007, 50011, 50013, 50019, 50031))   # bouton, case, lien, liste, menu, onglet
                if f > top: best, top = (name, (r.l + r.r) // 2, (r.t + r.b) // 2), f
            if best: break
            time.sleep(1.2)
        if not best: return miss
        if re.search(NOPAY, words(best[0])): return "Pour payer, je te laisse appuyer toi-même."
        if u.GetForegroundWindow() != w: return "La fenêtre a changé, je n'appuie pas."
        u.SetCursorPos(best[1], best[2]); time.sleep(.05); u.mouse_event(2, 0, 0, 0, 0); u.mouse_event(4, 0, 0, 0, 0); return "J'ai appuyé sur %s." % best[0][:60]
    finally:
        for p in reversed(held): com(p, 2)
        o.CoUninitialize()
HANG = ("se deconnecter", "deconnecter", "deconnexion", "raccrocher", "quitter l appel", "quitter le salon vocal", "disconnect", "leave call")
def hang_rate(n, kind): return 9 - HANG.index(words(n)) if kind == 50000 and words(n) in HANG else 0   # 50000 : un vrai bouton, pas la « Déconnexion » du compte
def discord_window():
    """La fenêtre de l'appli Discord, même réduite."""
    u, k = ctypes.windll.user32, ctypes.windll.kernel32; out = []; k.OpenProcess.restype = ctypes.c_void_p
    def one(h, _):
        if not u.IsWindowVisible(ctypes.c_void_p(h)): return True
        p = ctypes.c_ulong(); u.GetWindowThreadProcessId(ctypes.c_void_p(h), ctypes.byref(p)); q = k.OpenProcess(0x1000, 0, p.value)
        if q:
            b = ctypes.create_unicode_buffer(600); n = ctypes.c_ulong(600); k.QueryFullProcessImageNameW(ctypes.c_void_p(q), 0, b, ctypes.byref(n)); k.CloseHandle(ctypes.c_void_p(q))
            if re.fullmatch(r"discord(ptb|canary)?\.exe", os.path.basename(b.value).lower()) and u.GetWindowTextLengthW(ctypes.c_void_p(h)): out.append(h)
        return True
    u.EnumWindows(ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(one), None)
    return out[0] if out else None
def chord(*ks):
    u = ctypes.windll.user32
    for x in ks: u.keybd_event(x, 0, 0, 0)
    for x in reversed(ks): u.keybd_event(x, 0, 2, 0)
def to_front(w):
    u = ctypes.windll.user32; u.GetForegroundWindow.restype = ctypes.c_void_p
    if u.GetForegroundWindow() != w:
        if u.IsIconic(ctypes.c_void_p(w)): u.ShowWindow(ctypes.c_void_p(w), 9)
        key(0x86); u.SetForegroundWindow(ctypes.c_void_p(w)); time.sleep(.6)   # F23, une touche sans effet : Windows demande une action avant de changer de fenêtre
    return u.GetForegroundWindow() == w
def dcall(a):
    u = ctypes.windll.user32; u.GetForegroundWindow.restype = ctypes.c_void_p; w = discord_window()
    if not w: return "Discord n'est pas ouvert à l'écran sur ton PC. Ouvre sa fenêtre et redemande-moi."
    before = u.GetForegroundWindow(); pt = (ctypes.c_long * 2)(); u.GetCursorPos(ctypes.byref(pt))
    if not to_front(w): return "Windows ne me laisse pas passer sur Discord. Clique une fois sur Discord et redemande-moi."
    try:
        if a == "hang": t = tap(w, hang_rate, ""); return "J'ai raccroché l'appel Discord." if t.startswith("J'ai appuyé") else t or "Je ne trouve pas le bouton pour raccrocher. Tu es bien en appel ?"
        if a == "mute": chord(0x11, 0x10, 0x4D); return "J'ai basculé ton micro sur Discord."
        if a == "deaf": chord(0x11, 0x10, 0x44); return "J'ai basculé ton casque sur Discord."
        if a == "take": chord(0x11, 0x0D); return "Je décroche sur Discord."
        if a == "deny": key(0x1B); return "J'ai refusé l'appel Discord."
        return "Je ne sais pas faire ça."
    finally:
        time.sleep(.3)
        if a != "take" and before and before != w: u.SetForegroundWindow(ctypes.c_void_p(before)); u.SetCursorPos(pt[0], pt[1])
# ---------- la grosse liste : tout ce que Nora sait faire dans Windows ----------
class KI(ctypes.Structure): _fields_ = [("vk", ctypes.c_ushort), ("scan", ctypes.c_ushort), ("flags", ctypes.c_ulong), ("time", ctypes.c_ulong), ("extra", ctypes.c_void_p)]
class IU(ctypes.Union): _fields_ = [("ki", KI), ("pad", ctypes.c_ubyte * (32 if ctypes.sizeof(ctypes.c_void_p) == 8 else 24))]
class INPUT(ctypes.Structure): _fields_ = [("type", ctypes.c_ulong), ("u", IU)]
def write_text(t):
    """Tape un texte, accents et emojis compris. Jamais de touche Entrée."""
    b = re.sub(r"\s+", " ", t).encode("utf-16-le")
    for i in range(0, len(b), 2):
        a = (INPUT * 2)()
        for j, fl in enumerate((4, 6)): a[j].type = 1; a[j].u.ki = KI(0, b[i] | b[i + 1] << 8, fl, 0, None)
        ctypes.windll.user32.SendInput(2, a, ctypes.sizeof(INPUT)); time.sleep(.004)
def front_title():
    u = ctypes.windll.user32; u.GetForegroundWindow.restype = ctypes.c_void_p; w = u.GetForegroundWindow(); b = ctypes.create_unicode_buffer(300); u.GetWindowTextW(ctypes.c_void_p(w), b, 300); return w, b.value
CT, SH, ALT, WK = 0x11, 0x10, 0x12, 0x5B
CHORDS = {"tabnew": (CT, 0x54), "tabclose": (CT, 0x57), "tabback": (CT, SH, 0x54), "tabnext": (CT, 9), "tabprev": (CT, SH, 9), "reload": (0x74,), "winclose": (ALT, 0x73), "winleft": (WK, 0x25), "winright": (WK, 0x27), "winnext": (ALT, 0x1B), "desktop": (WK, 0x44), "full": (0x7A,), "clip": (WK, ALT, 0x47), "record": (WK, ALT, 0x52), "copy": (CT, 0x43), "paste": (CT, 0x56), "cut": (CT, 0x58), "all": (CT, 0x41), "undo": (CT, 0x5A), "redo": (CT, 0x59), "save": (CT, 0x53), "print": (CT, 0x50), "zoomin": (CT, 0xBB), "zoomout": (CT, 0xBD)}
FOLDERS = {"telechargement": "shell:Downloads", "document": "shell:Personal", "image": "shell:My Pictures", "video": "shell:My Video", "musique": "shell:My Music", "bureau": "shell:Desktop", "corbeille": "shell:RecycleBinFolder", "capture": "shell:Screenshots"}
PAGES = {"": "", "bluetooth": "bluetooth", "son": "sound", "ecran": "display", "affichage": "display", "wifi": "network-wifi", "reseau": "network", "mise a jour": "windowsupdate", "mises a jour": "windowsupdate", "appli": "appsfeatures", "applis": "appsfeatures", "application": "appsfeatures", "applications": "appsfeatures", "souris": "mousetouchpad", "imprimante": "printers", "imprimantes": "printers", "batterie": "batterysaver", "fond d ecran": "personalization-background"}
def big(n): return ("%.1f téraoctets" % (n / 1024 ** 4) if n >= 1024 ** 4 else "%d gigaoctets" % (n / 1024 ** 3) if n >= 1024 ** 3 else "%d mégaoctets" % (n / 1024 ** 2)).replace(".", ",")
def clean_temp():
    """Seulement ton dossier temporaire, seulement ce qui n'a pas bougé depuis un jour. Ce qui sert encore est laissé."""
    root = os.path.realpath(os.path.join(os.environ.get("LOCALAPPDATA", ""), "Temp")); got_ = 0; old = time.time() - 86400
    if not os.path.isdir(root) or os.path.basename(root).lower() != "temp": return 0
    for d, ds, fs in os.walk(root, topdown=False, followlinks=False):
        if os.path.normcase(os.path.realpath(d)) != os.path.normcase(d): continue   # raccourci vers un autre dossier : on n'y touche pas
        for f in fs:
            p = os.path.join(d, f)
            try:
                s = os.lstat(p)
                if max(s.st_mtime, s.st_ctime) < old: os.unlink(p); got_ += s.st_size
            except OSError: pass
        for x in ds:
            try:
                if os.lstat(os.path.join(d, x)).st_mtime < old: os.rmdir(os.path.join(d, x))   # seulement s'il est vide
            except OSError: pass
    return got_
class MEM(ctypes.Structure): _fields_ = [("n", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [(x, ctypes.c_ulonglong) for x in "abcdefg"]
class PWR(ctypes.Structure): _fields_ = [("ac", ctypes.c_ubyte), ("flag", ctypes.c_ubyte), ("pct", ctypes.c_ubyte), ("x", ctypes.c_ubyte), ("a", ctypes.c_ulong), ("b", ctypes.c_ulong)]
class QBIN(ctypes.Structure): _fields_ = [("n", ctypes.c_ulong), ("size", ctypes.c_longlong), ("num", ctypes.c_longlong)]
def sysdo(a):
    try: d = json.loads(a); k, v = str(d.get("k") or ""), str(d.get("v") or "")[:1000]
    except (ValueError, AttributeError): return "Je n'ai pas compris."
    u, sh, kr = ctypes.windll.user32, ctypes.windll.shell32, ctypes.windll.kernel32; quiet = 0x08000000
    if k in CHORDS or k in ("winmin", "winmax", "type"):
        w, t = front_title()
        if k not in ("desktop", "clip", "record", "winnext") and t in ("", "Nora", "Program Manager"): return "Clique d'abord sur la fenêtre que tu veux, puis redemande-moi."
        if k == "winmin": u.ShowWindow(ctypes.c_void_p(w), 6)
        elif k == "winmax": u.ShowWindow(ctypes.c_void_p(w), 3)
        elif k == "type":
            if re.search(NOWIN, words(t)): return "Ici, je n'écris pas : c'est un endroit sensible."
            write_text(v); return "C'est écrit."
        else: chord(*CHORDS[k])
        return {"clip": "Clip enregistré, si la Game Bar de Windows est activée.", "record": "J'ai lancé ou arrêté l'enregistrement de l'écran."}.get(k, "C'est fait.")
    if k == "bin":
        q = QBIN(); q.n = ctypes.sizeof(q); sh.SHQueryRecycleBinW(None, ctypes.byref(q))
        if not q.num: return "Ta corbeille est déjà vide."
        return "Corbeille vidée : %s de libérés." % big(q.size) if sh.SHEmptyRecycleBinW(None, None, 7) == 0 else "Windows n'a pas voulu vider la corbeille."
    if k == "newnote":
        try: os.startfile("notepad.exe")
        except OSError: return "Windows n'a pas voulu ouvrir le Bloc-notes."
        for _ in range(16):   # le Bloc-notes de Windows 11 rouvre les anciens textes : on ajoute une page vide
            time.sleep(.25); w, t = front_title()
            if re.search(r"bloc notes|notepad", words(t)): time.sleep(.5); chord(CT, 0x4E); return "Voilà un bloc-notes vide."
        return "J'ouvre le Bloc-notes sur ton PC."
    if k == "temp": return "C'est nettoyé : %s de libérés." % big(clean_temp())
    if k == "folder" and v in FOLDERS: os.startfile(FOLDERS[v]); return "Voilà."
    if k == "explorer": subprocess.Popen(["explorer.exe"]); return "Voilà."
    if k == "taskmgr": sh.ShellExecuteW(None, "open", "taskmgr.exe", None, None, 1); return "Voilà."
    if k == "settings" and v in PAGES: os.startfile("ms-settings:" + PAGES[v]); return "Voilà les réglages."
    if k == "volume":
        n = max(0, min(100, int(v or 0))); key(0xAE, 50); key(0xAF, round(n / 2)); return "Le son du PC est à %d pour cent." % (round(n / 2) * 2)
    if k == "offin": subprocess.run(["shutdown", "/a"], creationflags=quiet, capture_output=True); n = max(1, min(1440, int(v or 0))); subprocess.run(["shutdown", "/s", "/t", str(n * 60)], creationflags=quiet, capture_output=True); return "D'accord, ton PC s'éteint dans %d minutes. Dis annule l'extinction pour arrêter." % n
    if k == "offcancel": return "C'est annulé." if subprocess.run(["shutdown", "/a"], creationflags=quiet, capture_output=True).returncode == 0 else "Aucune extinction n'était prévue."
    if k in ("extend", "clone"): subprocess.Popen(["displayswitch.exe", "/" + k], creationflags=quiet); return "C'est fait."
    if k == "screenoff": u.PostMessageW(ctypes.c_void_p(0xFFFF), 0x112, 0xF170, 2); return "J'éteins les écrans. Bouge la souris pour les rallumer."
    if k in ("dark", "light"):
        import winreg
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as h:
            for n in ("AppsUseLightTheme", "SystemUsesLightTheme"): winreg.SetValueEx(h, n, 0, winreg.REG_DWORD, int(k == "light"))
        u.SendMessageTimeoutW(ctypes.c_void_p(0xFFFF), 0x1A, 0, ctypes.c_wchar_p("ImmersiveColorSet"), 2, 500, None); return "Thème %s activé." % ("clair" if k == "light" else "sombre")
    if k == "disk":
        o = []
        for x in "CDEFGH":
            try: s = shutil.disk_usage(x + ":\\"); o.append("%s libres sur %s, sur %s" % (big(s.free), x, big(s.total)))
            except OSError: pass
        return "Il reste " + ", et ".join(o[:3]) + "."
    kr.GetTickCount64.restype = ctypes.c_ulonglong; mn = kr.GetTickCount64() // 60000; up = "%d heure%s et %d minutes" % (mn // 60, "s" if mn >= 120 else "", mn % 60) if mn >= 60 else "%d minutes" % mn
    if k == "uptime": return "Ton PC est allumé depuis %s." % up
    if k == "battery":
        p = PWR(); kr.GetSystemPowerStatus(ctypes.byref(p)); return "Ce PC n'a pas de batterie." if p.pct > 100 or p.flag & 128 else "Batterie du PC à %d pour cent." % p.pct
    if k == "state":
        m = MEM(); m.n = ctypes.sizeof(m); kr.GlobalMemoryStatusEx(ctypes.byref(m)); return "Mémoire utilisée à %d pour cent, %s libres sur le disque, allumé depuis %s." % (m.load, big(shutil.disk_usage("C:\\").free), up)
    return "Je ne sais pas encore faire ça sur le PC."
def dm_ok(title, name):
    """Le titre de Discord doit montrer un message privé avec cette personne : « @Nom - Discord »."""
    t = title.strip(); t = re.sub(r"^\(\d+\)\s*|^[•●]\s*", "", t); t = re.sub(r"^Discord\s*[|-]\s*|\s*[|-]\s*Discord$", "", t).strip()
    return not re.search(r"[#|]", t) and t.lower() not in ("", "discord", "amis", "friends") and fits(name, t.lstrip("@")) >= 2
def dm(a):
    """Écrit à une personne dans la fenêtre Discord ouverte, après ton « oui » sur le téléphone."""
    try: d = json.loads(a); to, text = re.sub(r"[\r\n]", " ", str(d["to"])).strip().lstrip("@")[:40], str(d["text"])[:1500]
    except (ValueError, KeyError, TypeError): return "Je n'ai pas compris."
    u = ctypes.windll.user32; w = discord_window()
    if not w: return "Discord n'est pas ouvert à l'écran sur ton PC. Ouvre sa fenêtre et redemande-moi."
    if not to_front(w): return "Windows ne me laisse pas passer sur Discord. Clique une fois sur Discord et redemande-moi."
    here = lambda: front_title()[0] == w
    chord(CT, 0x4B); time.sleep(.7)
    if not here(): return "La fenêtre a changé, je n'ai rien envoyé."
    write_text("@" + to); time.sleep(1.3)
    if not here(): return "La fenêtre a changé, je n'ai rien envoyé."
    key(0x0D); time.sleep(1.5); _, t = front_title()
    if not here() or not dm_ok(t, to): key(0x1B); return "Je n'ai pas trouvé la conversation avec %s sur Discord. Je n'ai rien envoyé." % to
    write_text(text); time.sleep(.3)
    if not here() or front_title()[1] != t: return "La conversation a changé, je n'ai rien envoyé."
    key(0x0D); return "C'est envoyé à %s sur Discord." % to
ALL = """MESSAGES
Envoie un message à maman que j'arrive
Envoie un message à Tiziano sur Discord que je joue ce soir   (PC allumé, Discord ouvert)
Écris à Tiziano sur Snap que salut   (aussi Insta, WhatsApp, Messenger, TikTok, Telegram)
Ils m'ont dit quoi ?   Ils m'ont dit quoi sur Snap ?   Tiziano m'a dit quoi ?
Réponds à Tiziano que oui   Appelle maman

PC
Allume mon PC   Éteins mon PC   Mets mon PC en veille   Redémarre mon PC   Verrouille mon PC
Éteins mon PC dans 30 minutes   Annule l'extinction
Vide la corbeille   Nettoie mon PC   Ouvre le dossier téléchargements   Combien il reste de place
Ouvre Fortnite sur mon PC   Ferme Discord sur mon PC   Mets-moi en mode travail
Nouvel onglet   Ferme l'onglet   Rouvre l'onglet   Onglet suivant   Actualise la page
Réduis tout   Agrandis la fenêtre   Fenêtre à gauche   Fenêtre à droite   Ferme la fenêtre   Plein écran
Mets le son à 30 sur mon PC   Coupe le son sur mon PC   Pause sur mon PC
Clippe ça   Enregistre l'écran   Fais une capture d'écran sur mon PC
Mode sombre   Mode clair   Éteins l'écran sur mon PC   Étends l'écran   Gestionnaire des tâches
Copie, colle, annule, enregistre, sélectionne tout, zoome   (ajoute « sur mon PC »)
Écris bonjour tout le monde sur mon PC   Ouvre les réglages du son sur mon PC
Coupe l'appel Discord   Coupe mon micro   Décroche   Refuse l'appel   Fais-moi un serveur Discord gaming

TÉLÉPHONE
Ouvre TikTok   Ouvre Snapchat sur mon téléphone   Ouvre Netflix sur mon PC   Ouvre un bloc-notes vide
Appuie sur Suivant   Reviens en arrière   Retour à l'accueil   Montre mes applis ouvertes
Montre mes notifications   Fais une capture d'écran   Verrouille mon téléphone   Prends une photo
Scanne un QR code (elle dit d'où il vient, et ajoute sur Snap)
Ouvre les réglages du bluetooth   Mets le wifi   Mets mon téléphone en vibreur   Fais sonner mon téléphone
Allume la lampe   Monte le son   Mets un réveil à 7 heures   Mets un minuteur de 10 minutes
Rappelle-moi de téléphoner à maman à 18 heures   Mes rappels   Il me reste combien de temps
Note que j'ai garé la voiture au parking   Lis mes notes   Enlève le lait de ma liste

LE RESTE
Allume ma PlayStation   Mets mes likes   Mets Angerfist   Musique suivante   Mets Shrek sur Netflix
Quelle heure est-il   Quel temps fait-il demain   Combien font 12 fois 8   Ajoute du lait à ma liste
Emmène-moi à Namur   C'est où le McDo le plus proche   Il est quelle heure à New York
C'est quand Noël   20% de 150   Convertis 5 miles en kilomètres   Répète   Pile ou face   Et toutes tes questions."""
def failed(src, q, a, at=None):
    """Ce que Nora a raté, gardé sur ce PC seulement, pour pouvoir la corriger."""
    try: w = time.strftime("%d/%m %H:%M", time.localtime(float(at) / 1000 if at else None))
    except (TypeError, ValueError, OSError, OverflowError): w = time.strftime("%d/%m %H:%M")
    cfg["fails"] = (cfg.get("fails") or [])[-79:] + [[w, src, q, a]]; save()
def act(c, a, how=""):
    if c == "open": return open_app(a, how != "strict")
    if c == "scene":
        try: s = json.loads(a); items = [str(x)[:200] for x in s["items"]][:20]
        except (ValueError, KeyError, TypeError): return "Je n'ai pas compris ce mode."
        ok, no = [], []
        for x in items:
            if re.match(r"(https?://)?[\w-]+(\.[\w-]+)+(/\S*)?$", x) and not os.path.exists(x) and not x.lower().endswith((".exe", ".lnk", ".bat", ".jar", ".pyw")):
                webbrowser.open(x if x.startswith("http") else "https://" + x); ok.append(x); time.sleep(.8); continue
            if os.path.isabs(x):
                try: os.startfile(x); ok.append(os.path.splitext(os.path.basename(x))[0])
                except OSError: no.append(os.path.basename(x))
            else: (no if open_app(x).startswith(("Je ne trouve", "Windows", "Je n'ai")) else ok).append(x)
            time.sleep(.8)
        t = "Mode %s : j'ouvre %s." % (s.get("name", ""), ", ".join(ok)) if ok else "Mode %s." % s.get("name", "")
        return t + (" Je ne trouve pas %s." % ", ".join(no) if no else "")
    if c == "find":
        if not re.match(r"https://(www|open|play)?\.?(netflix|youtube|primevideo|disneyplus|twitch|tiktok|spotify|crunchyroll|google|amazon|kick)\.(com|tv|com\.be)/", a): return "Je ne connais pas ce site."
        webbrowser.open(a); return "Je cherche ça sur ton PC."
    if c == "site":
        if not re.match(r"https://[a-z0-9.-]+\.[a-z]{2,6}(/|$)", a): return "Cette adresse ne va pas."
        webbrowser.open(a); return "J'ouvre le site sur ton PC."
    if c == "press": return press(a)
    if c == "dcall": return dcall(a)
    if c == "sys": return sysdo(a)
    if c == "dm": return dm(a)
    if c == "server": return server_start(a)
    if c == "serverok": return server_go()
    if c == "close": return close_app(a)
    if c == "vol": key({"+": 0xAF, "-": 0xAE}.get(a, 0xAD), 1 if a == "0" else 5); return "C'est fait."
    if c == "media": key({"next": 0xB0, "prev": 0xB1}.get(a, 0xB3)); return "C'est fait."
    return "Je ne sais pas faire ça sur le PC."
def send_games(l):
    try: l.send(json.dumps({"t": "games", "l": catalog()[1][:400]}))
    except Exception: pass

def power(what):
    if what == "lock": ctypes.windll.user32.LockWorkStation()
    elif what == "sleep": ctypes.windll.powrprof.SetSuspendState(0, 0, 0)
    else: subprocess.Popen(["shutdown", "/r" if what == "restart" else "/s", "/t", "0"], creationflags=0x08000000)

# ---------- Discord : un bouton, dans le navigateur où tu es déjà connecté ----------
oauth = {}
def pythonw():
    p = os.path.join(os.path.dirname(sys.executable), "pythonw.exe"); return p if os.path.exists(p) else sys.executable
def discord_start():
    if WIN:
        import winreg
        root = r"Software\Classes\discord-" + DISCORD_ID
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, root) as k: winreg.SetValueEx(k, "", 0, 1, "URL:Nora"); winreg.SetValueEx(k, "URL Protocol", 0, 1, "")
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, root + r"\shell\open\command") as k: winreg.SetValueEx(k, "", 0, 1, '"%s" "%s" "%%1"' % (pythonw(), os.path.abspath(__file__)))
    oauth["v"], oauth["state"] = secrets.token_urlsafe(48), secrets.token_urlsafe(16)
    ch = base64.urlsafe_b64encode(hashlib.sha256(oauth["v"].encode()).digest()).rstrip(b"=").decode()
    webbrowser.open("https://discord.com/oauth2/authorize?" + urllib.parse.urlencode({"client_id": DISCORD_ID, "response_type": "code", "redirect_uri": REDIRECT, "scope": "identify", "state": oauth["state"], "code_challenge": ch, "code_challenge_method": "S256"}))
def http(url, data=None, head=None):
    return urllib.request.urlopen(urllib.request.Request(url, urllib.parse.urlencode(data).encode() if data else None, dict(UA, **(head or {}))), timeout=20).read()
def discord_done(url):
    try:
        q = {k: v[0] for k, v in urllib.parse.parse_qs(urllib.parse.urlparse(url).query).items()}
        if not oauth.get("state") or q.get("state") != oauth.pop("state") or "code" not in q: raise ValueError(q.get("error", "réessaie"))
        t = json.loads(http("https://discord.com/api/oauth2/token", {"client_id": DISCORD_ID, "grant_type": "authorization_code", "code": q["code"], "redirect_uri": REDIRECT, "code_verifier": oauth["v"]}))
        u = json.loads(http("https://discord.com/api/users/@me", head={"Authorization": "Bearer " + t["access_token"]}))
        cfg["set"]["discordName"] = u.get("global_name") or u["username"]; save(); push(); ev.put(("fill", None)); ev.put(("note", "Discord est connecté : " + cfg["set"]["discordName"]))
    except Exception as e: ev.put(("note", "Discord n'a pas marché (%s)." % str(e)[:80]))

# ---------- module Messages : installation par câble, avec l'outil officiel de Google ----------
TOOLS = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"
ADB_ENV = dict(os.environ)
def adb(*a, t=90):
    r = subprocess.run([os.path.join(DIR, "platform-tools", "adb.exe" if WIN else "adb")] + list(a), capture_output=True, timeout=t, env=ADB_ENV, creationflags=0x08000000 if WIN else 0)
    return (r.stdout + r.stderr).decode("utf-8", "ignore").strip()
NEED = ("adb.exe", "AdbWinApi.dll", "AdbWinUsbApi.dll") if WIN else ("adb",)
def tools(say):
    """Télécharge l'outil, le copie à part, vérifie qu'il est complet, puis seulement le met en place."""
    home = os.path.join(DIR, "platform-tools"); full = lambda d: all(os.path.getsize(os.path.join(d, f)) > 0 if os.path.exists(os.path.join(d, f)) else False for f in NEED)
    if full(home): return
    say("Je télécharge l'outil de Google (une seule fois)…"); tmp = os.path.join(DIR, "tools-new"); shutil.rmtree(tmp, True); os.makedirs(tmp)
    with zipfile.ZipFile(io.BytesIO(http(TOOLS))) as f: f.extractall(tmp)
    if not full(os.path.join(tmp, "platform-tools")): raise OSError("il manque un fichier. Ton antivirus l'a peut-être enlevé")
    shutil.rmtree(home, True)
    if os.path.exists(home): raise OSError("ferme la fenêtre d'erreur adb.exe, puis réessaie")
    os.rename(os.path.join(tmp, "platform-tools"), home); shutil.rmtree(tmp, True)
cabling = threading.Lock()
def cable(wifi=None):
    if not cabling.acquire(False): return
    try: cable_(wifi)
    finally: cabling.release()
def phones(): return [list(m) for m in re.findall(r"(?m)^(\S.*?)\s+(device|unauthorized|offline|recovery|authorizing|connecting|no permissions)\b", "\n".join(l for l in adb("devices").splitlines() if not l.startswith(("List of", "* "))))]
def why():
    """Demande à Windows ce qu'il voit au bout du câble, pour dire ce qui bloque vraiment."""
    if not WIN: return "Je ne vois pas le téléphone."
    try:
        q = "Get-CimInstance Win32_PnPEntity | Where-Object {$_.Present -and ($_.CompatibleID -match 'Class_FF&SubClass_42' -or $_.DeviceID -match 'USB.VID_(339B|12D1|18D1|2717|04E8|22D9|2D95)')} | ForEach-Object { [string]($_.CompatibleID -match 'Class_FF&SubClass_42').Count + '|' + $_.ConfigManagerErrorCode }"
        o = subprocess.run(["powershell", "-NoProfile", "-Command", q], capture_output=True, timeout=25, creationflags=0x08000000).stdout.decode("utf-8", "ignore")
    except Exception: return "Je ne vois pas le téléphone. Vérifie le câble et le débogage USB."
    return diag([l.strip().split("|") for l in o.splitlines() if "|" in l])
def diag(l):
    if not l: return "Windows ne voit pas du tout ton téléphone : essaie un autre câble ou une autre prise USB. Ou installe par wifi, juste en dessous."
    a = [x[1] for x in l if x[0] != "0"]
    if not a: return "Windows voit ton téléphone, mais le débogage USB est éteint. Rallume-le sur le téléphone. S'il est déjà allumé, éteins-le puis rallume-le."
    if any(c != "0" for c in a): return "Windows voit ton téléphone, mais il lui manque un pilote. Le plus simple : installe par wifi, juste en dessous."
    return "Windows voit ton téléphone, mais il ne répond pas. Débranche, rebranche, et touche Autoriser sur le téléphone. Ou installe par wifi, juste en dessous."
def ready(): return any(x[1] == "device" for x in phones())
def scan(ip):
    """Cherche sur ton téléphone le port du débogage sans fil (il change à chaque fois)."""
    q, out = queue.Queue(), []
    for p in range(30000, 50000): q.put(p)
    def go():
        while True:
            try: p = q.get_nowait()
            except queue.Empty: return
            k = socket.socket(); k.settimeout(.6)
            try:
                if k.connect_ex((ip, p)) == 0: out.append(p)
            except OSError: pass
            finally: k.close()
    t = [threading.Thread(target=go, daemon=True) for _ in range(250)]
    for x in t: x.start()
    for x in t: x.join(90)
    return out
# ---------- QR code et recherche du téléphone : pour l'installer sans rien recopier ----------
def qr(text):
    """QR code version 3, niveau L, pour un texte court (53 octets au plus). Rend une grille de 0 et de 1."""
    d = text.encode(); assert len(d) <= 53
    bits = "0100" + format(len(d), "08b") + "".join(format(x, "08b") for x in d) + "0000"; bits += "0" * (-len(bits) % 8)
    cw = [int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)][:55]; cw += [(0xEC, 0x11)[i % 2] for i in range(55 - len(cw))]
    ex, lg, x = [0] * 512, [0] * 256, 1
    for i in range(255): ex[i] = ex[i + 255] = x; lg[x] = i; x = x << 1 ^ (0x11D if x & 128 else 0)
    g = [1]
    for i in range(15):   # polynôme de correction d'erreurs
        n = g + [0]
        for j, c in enumerate(g): n[j + 1] ^= ex[lg[c] + i] if c else 0
        g = n
    r = cw + [0] * 15
    for i in range(55):
        if r[i]:
            h = lg[r[i]]
            for j, c in enumerate(g): r[i + j] ^= ex[h + lg[c]]
    stream = "".join(format(c, "08b") for c in cw + r[55:]) + "0" * 7
    n = 29; m = [[None] * n for _ in range(n)]
    def finder(y, x):
        for a in range(-1, 8):
            for b in range(-1, 8):
                if 0 <= y + a < n and 0 <= x + b < n: m[y + a][x + b] = int(0 <= a < 7 and 0 <= b < 7 and (a in (0, 6) or b in (0, 6) or (1 < a < 5 and 1 < b < 5)))
    finder(0, 0); finder(0, n - 7); finder(n - 7, 0)
    for a in range(-2, 3):
        for b in range(-2, 3): m[22 + a][22 + b] = int(max(abs(a), abs(b)) != 1)
    for i in range(8, n - 8): m[6][i] = m[i][6] = 1 - i % 2
    f = 0b01 << 3; e = f << 10   # niveau L, masque 0
    for i in range(14, 9, -1):
        if e >> i & 1: e ^= 0x537 << (i - 10)
    f = (f << 10 | e) ^ 0x5412; F = [f >> i & 1 for i in range(15)]
    for i in range(15):
        y, x = (i, 8) if i < 6 else (i + 1, 8) if i < 8 else (n - 15 + i, 8); m[y][x] = F[i]
        y, x = (8, n - 1 - i) if i < 8 else (8, 7) if i == 8 else (8, 14 - i); m[y][x] = F[i]
    m[n - 8][8] = 1; k = 0; x = n - 1; up = True
    while x > 0:
        if x == 6: x -= 1
        for y in (range(n - 1, -1, -1) if up else range(n)):
            for c in (x, x - 1):
                if m[y][c] is None: m[y][c] = int(stream[k]) ^ int((y + c) % 2 == 0); k += 1
        up = not up; x -= 2
    return m
seen_adb = {}   # ce que Nora voit depuis le téléphone lui-même
def mdns(kind, wait=1.2):
    """Demande au réseau de la maison qui propose « pairing » ou « connect » : {nom: "ip:port"}."""
    svc = "_adb-tls-%s._tcp.local" % kind; q = struct.pack(">6H", 0, 0, 1, 0, 0, 0) + b"".join(bytes([len(p)]) + p.encode() for p in svc.split(".")) + b"\0" + struct.pack(">2H", 12, 0x8001); out, socks = {}, []
    ips = {""}
    try: ips |= {a for a in socket.gethostbyname_ex(socket.gethostname())[2] if not a.startswith("127.")}
    except OSError: pass
    for a in ips:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.settimeout(.15)
        try:
            if a: s.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_IF, socket.inet_aton(a)); s.bind((a, 0))
            s.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 4); s.sendto(q, ("224.0.0.251", 5353)); socks.append(s)
        except OSError: s.close()
    end = time.time() + wait
    while time.time() < end and socks:
        for s in socks:
            try: d, w = s.recvfrom(9000)
            except OSError: continue
            try: out.update({n: "%s:%d" % (w[0], p) for n, p in srv(d, svc)})
            except (IndexError, struct.error, UnicodeDecodeError): pass
    for s in socks: s.close()
    return out
def srv(d, svc):
    def name(i, depth=0):
        o = []; end = None
        while True:
            c = d[i]
            if c == 0: i += 1; break
            if c >= 192:
                if depth > 10: raise IndexError
                o += name((c & 63) << 8 | d[i + 1], depth + 1)[0]; i += 2; break
            o.append(d[i + 1:i + 1 + c].decode()); i += 1 + c
        return o, i
    _, _, nq, a, b, c = struct.unpack(">6H", d[:12]); i = 12; out = []
    for _ in range(nq): i = name(i)[1] + 4
    for _ in range(a + b + c):
        n, i = name(i); t, _, _, l = struct.unpack(">2HIH", d[i:i + 10]); i += 10
        if t == 33 and ".".join(n[1:]).lower() == svc: out.append((n[0], struct.unpack(">H", d[i + 4:i + 6])[0]))
        i += l
    return out
def adb_find(kind, name=None):
    """Trois façons de trouver le téléphone : le réseau, l'outil de Google, et Nora sur le téléphone."""
    got_ = mdns(kind)
    for n, a in re.findall(r"(?m)^(\S+)\s+_adb-tls-%s\._tcp\.?\s+(\d+\.\d+\.\d+\.\d+:\d+)" % kind, adb("mdns", "services", t=15)): got_.setdefault(n, a)
    t = seen_adb.get(kind)
    if t and time.time() - t[2] < 300 and cfg.get("ip"): got_.setdefault(t[0], "%s:%d" % (cfg["ip"], t[1]))
    return got_.get(name) if name else next(iter(got_.values()), None)
def by_qr(name, pw, say):
    say("Vise le QR code avec le téléphone : Débogage sans fil, « Associer l'appareil avec un code QR »."); end = time.time() + 240; a = None
    while not a and time.time() < end and not qr_stop.is_set(): a = adb_find("pairing", name)
    if qr_stop.is_set(): raise OSError("annulé")
    if not a: raise OSError("je n'ai pas vu le téléphone. Vérifie qu'il est sur le wifi de la maison")
    say("Téléphone trouvé ! Je l'associe…"); o = adb("pair", a, pw, t=40)
    if "Successfully paired" not in o: raise OSError("le téléphone a refusé. Ferme cette fenêtre et recommence")
    link_up(a.split(":")[0], say)
def link_up(ip, say):
    say("C'est associé ! Je me connecte…")
    for _ in range(12):
        if ready(): return
        c = adb_find("connect")
        if c: adb("connect", c, t=20)
        if ready(): return
        time.sleep(1)
    by_wifi(ip + ":1", "", say)
qr_stop = threading.Event()
def by_wifi(addr, code, say):
    """Débogage sans fil d'Android 11 et plus : le téléphone affiche une adresse et un code."""
    ip = addr.split(":")[0]
    if code:
        say("J'associe le téléphone…"); o = adb("pair", addr, code, t=40)
        if "Successfully paired" not in o: raise OSError("le téléphone a refusé : " + ("le code n'est pas bon" if re.search("password|code", o, re.I) else "je ne trouve pas cette adresse, ou la fenêtre du code est fermée") + ". Rouvre « Associer avec un code » et recopie les nouveaux chiffres")
        say("Code accepté ! Je me connecte au téléphone…")
    elif "connected to" in adb("connect", addr, t=30) and ready(): return
    for _ in range(5):
        if ready(): return
        for a in re.findall(r"_adb-tls-connect\._tcp\.?\s+(\d+\.\d+\.\d+\.\d+:\d+)", adb("mdns", "services", t=15)):
            if a.split(":")[0] == ip: adb("connect", a, t=20)
        time.sleep(1.5)
    say("Code accepté ! Je cherche la bonne porte du téléphone, environ 1 minute…")
    for p in scan(ip):
        adb("connect", "%s:%d" % (ip, p), t=15)
        if ready(): return
        adb("disconnect", "%s:%d" % (ip, p), t=10)
    raise OSError("le code est bon, mais le téléphone ne répond pas. Laisse la page Débogage sans fil ouverte et l'écran allumé. Écris l'adresse affichée sur cette page, laisse Code vide, et reclique")
def cable_(wifi=None):
    """Installe le module et donne les 3 autorisations annoncées dans la fenêtre. Rien d'autre."""
    say = lambda t, bad=False: ev.put(("cable", (t, bad)))
    try:
        tools(say)
        ADB_ENV.pop("ANDROID_SERIAL", None); adb("kill-server", t=15); adb("start-server", t=30)
        if wifi and wifi[0] == "qr": by_qr(wifi[1], wifi[2], say); wifi = (cfg.get("ip") or "", "")
        elif wifi and not wifi[0]:
            say("Je cherche le téléphone…"); a = None; end = time.time() + 25
            while not a and time.time() < end: a = adb_find("pairing")
            if not a: raise OSError("je ne vois pas la fenêtre du code sur le téléphone. Essaie plutôt le QR code")
            wifi = (a, wifi[1]); by_wifi(a, wifi[1], say)
        elif wifi: by_wifi(wifi[0], wifi[1], say)
        say("Je cherche ton téléphone…"); end = time.time() + 60; told = ""; tries = 0; now = ""
        while True:
            l = phones(); ok = [x[0] for x in l if x[1] == "device"]
            if ok: break
            if l: now = "Sur le téléphone, touche Autoriser (coche « Toujours autoriser »)."
            elif wifi: now = "Je reconnecte le téléphone…"; by_wifi(wifi[0], "", say)
            elif tries % 5 == 0: now = why()
            tries += 1
            if now != told: say(now); told = now
            if time.time() > end: return say(now, True)
            time.sleep(2)
        if len({adb("-s", x, "shell", "getprop", "ro.serialno") for x in ok}) > 1: return say("Il y a plusieurs téléphones branchés. Laisse seulement le tien.", True)
        ADB_ENV["ANDROID_SERIAL"] = ok[0]
        if "package:" not in adb("shell", "pm", "path", "be.math0235.nora"): return say("Installe d'abord Nora sur le téléphone.", True)
        say("J'installe le module. Si le téléphone demande, accepte."); v = json.loads(http(UPDATE + "version.json?t=%d" % time.time())); b = http(UPDATE + "Nora-Messages.apk?t=%d" % time.time())
        if hashlib.sha256(b).hexdigest() != v.get("msgSha"): return say("Le fichier est abîmé ou pas encore en ligne. Réessaie dans quelques minutes.", True)
        p = os.path.join(DIR, "Nora-Messages.apk")
        with open(p, "wb") as f: f.write(b)
        o = adb("install", "-r", p, t=180)
        if "Success" not in o: return say("Le téléphone a refusé l'installation : " + (o.splitlines() or ["?"])[-1][:140], True)
        adb("shell", "cmd", "notification", "allow_listener", "be.math0235.nora.messages/be.math0235.nora.messages.Listener")
        adb("shell", "appops", "set", "be.math0235.nora", "SYSTEM_ALERT_WINDOW", "allow"); adb("shell", "dumpsys", "deviceidle", "whitelist", "+be.math0235.nora")
        hand = ""
        try:
            b = http(UPDATE + "Nora-Mains.apk?t=%d" % time.time())
            if hashlib.sha256(b).hexdigest() != v.get("handSha"): raise ValueError("fichier abîmé")
            p = os.path.join(DIR, "Nora-Mains.apk"); say("J'installe les mains de Nora…")
            with open(p, "wb") as f: f.write(b)
            if "Success" not in adb("install", "-r", p, t=180): raise ValueError("refusé par le téléphone")
            me = "be.math0235.nora.mains/be.math0235.nora.mains.Hands"; cur = adb("shell", "settings", "get", "secure", "enabled_accessibility_services").strip()
            l = [x for x in cur.split(":") if re.fullmatch(r"[\w.]+/[\w.$]+", x) and x != me] + [me]   # on garde ceux qui sont déjà activés
            adb("shell", "settings", "put", "secure", "enabled_accessibility_services", "'" + ":".join(l) + "'"); adb("shell", "settings", "put", "secure", "accessibility_enabled", "1")
            if me not in adb("shell", "settings", "get", "secure", "enabled_accessibility_services"): raise ValueError("à activer dans Paramètres, Accessibilité, Nora Mains")
        except Exception as e: hand = " Mais pas les mains : %s." % str(e)[:90]
        ok = "be.math0235.nora.messages" in adb("shell", "settings", "get", "secure", "enabled_notification_listeners")
        adb("shell", "am", "start", "-n", "be.math0235.nora/.MainActivity"); say("C'est installé ! Tu peux débrancher, et couper le débogage USB." + hand if ok else "Le module est installé. Il reste à l'activer : téléphone, Paramètres, « Accès aux notifications », Nora Messages.", not ok)
    except Exception as e: say("Ça a raté (%s)." % str(e)[:120], True)
    finally:
        try: adb("kill-server", t=10)
        except Exception: pass

# ---------- PlayStation : la clé que NOX REMOTE a reçue quand tu as associé la console ----------
def qt(v):
    """NOX REMOTE range ses réglages au format Qt : @ByteArray(...), en texte ou en binaire."""
    if isinstance(v, bytes): v = v.decode("utf-16-le", "ignore")
    return v if isinstance(v, str) else ""
def console(v):
    m = re.match(r"@ByteArray\(([0-9a-fA-F]{6,8})(?![0-9a-fA-F])", qt(v.get("rp_regist_key")))
    if not m: return None
    try: ps5 = int(v.get("target") or 0) >= 1000000
    except ValueError: ps5 = True
    return {"name": qt(v.get("server_nickname"))[:40] or ("PS5" if ps5 else "PS4"), "ps5": ps5, "key": m.group(1).lower(), "ip": ""}
def consoles():
    import winreg
    out = []
    def vals(k): return {n: d for n, d, _ in (winreg.EnumValue(k, i) for i in range(winreg.QueryInfoKey(k)[1]))}
    def subs(k): return [winreg.EnumKey(k, i) for i in range(winreg.QueryInfoKey(k)[0])]
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Chiaki") as top:
            for app in subs(top):
                try:
                    with winreg.OpenKey(top, app + r"\registered_hosts") as h:
                        for n in subs(h):
                            with winreg.OpenKey(h, n) as k: c = console(vals(k))
                            if c and c["key"] not in [x["key"] for x in out]: out.append(c)
                except OSError: pass
    except OSError: pass
    return sorted(out, key=lambda c: not c["ps5"])

def nox_account():
    """L'identifiant PSN que NOX REMOTE connaît déjà, s'il est sur ce PC."""
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Chiaki\Chiaki\settings") as k: v = qt(winreg.QueryValueEx(k, "psn_account_id")[0])
        return v if len(base64.b64decode(v)) == 8 else ""
    except (OSError, ValueError): return ""

# ---------- associer la console dans Nora : compte PSN + code à 8 chiffres (protocole public de PS Remote Play) ----------
PSN = "https://auth.api.sonyentertainmentnetwork.com/2.0/oauth/"; PSBACK = "https://remoteplay.dl.playstation.net/remoteplay/redirect"
PSID = ("ba495a24-818c-472b-b12d-ff231c1b5745", "mvaiZkRsAsI1IBkY")   # identifiants publics de l'appli PS Remote Play, pas les tiens
def psn_page(): return PSN + "authorize?" + urllib.parse.urlencode({"service_entity": "urn:service-entity:psn", "response_type": "code", "client_id": PSID[0], "redirect_uri": PSBACK, "scope": "psn:clientapp", "request_locale": "fr_FR", "ui": "pr", "service_logo": "ps", "layout_type": "popup", "smcid": "remoteplay", "prompt": "always", "PlatformPrivacyWs1": "minimal"})
def psn_account(back):
    """Adresse de la page de fin -> identifiant du compte. Rien d'autre n'est gardé, ni jeton ni mot de passe."""
    q = urllib.parse.parse_qs(urllib.parse.urlsplit(back.strip()).query).get("code") if back.strip().startswith(PSBACK) else None
    if not q: raise ValueError("Ce n'est pas la bonne adresse. Copie toute l'adresse de la page où il est écrit « redirect ».")
    h = {"Authorization": "Basic " + base64.b64encode(":".join(PSID).encode()).decode(), "Content-Type": "application/x-www-form-urlencoded"}
    def get(u, d=None):
        with urllib.request.urlopen(urllib.request.Request(u, d, h), timeout=12) as f: return json.loads(f.read())
    try: t = get(PSN + "token", urllib.parse.urlencode({"grant_type": "authorization_code", "code": q[0], "redirect_uri": PSBACK, "scope": "psn:clientapp"}).encode())["access_token"]; n = int(get(PSN + "token/" + urllib.parse.quote(t, safe=""))["user_id"])
    except (OSError, KeyError, ValueError): raise ValueError("Sony a refusé. L'adresse ne marche qu'une fois : reconnecte-toi et copie la nouvelle.")
    return base64.b64encode(n.to_bytes(8, "little")).decode()

def _box():
    p = q = 1; b = [0x63] * 256
    while True:
        p = p ^ (p << 1) & 255 ^ (0x1b if p & 128 else 0); q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 255
        if q & 128: q ^= 9
        b[p] = q ^ (q << 1 | q >> 7) & 255 ^ (q << 2 | q >> 6) & 255 ^ (q << 3 | q >> 5) & 255 ^ (q << 4 | q >> 4) & 255 ^ 0x63
        if p == 1: return b
SB = _box()
def aes(key, blk):
    """Un bloc AES-128 (Python n'en a pas de base)."""
    k = [list(key[i:i + 4]) for i in range(0, 16, 4)]; rc = 1; x2 = lambda a: (a << 1 ^ (27 if a & 128 else 0)) & 255
    for i in range(4, 44):
        t = k[-1]
        if i % 4 == 0: t = [SB[a] for a in t[1:] + t[:1]]; t[0] ^= rc; rc = x2(rc)
        k.append([a ^ b for a, b in zip(k[i - 4], t)])
    rk = [sum(k[i:i + 4], []) for i in range(0, 44, 4)]; s = [a ^ b for a, b in zip(blk, rk[0])]
    for n in range(1, 11):
        s = [SB[s[(i + 4 * (i % 4)) % 16]] for i in range(16)]
        if n < 10: s = [x2(s[c + j]) ^ x2(s[c + (j + 1) % 4]) ^ s[c + (j + 1) % 4] ^ s[c + (j + 2) % 4] ^ s[c + (j + 3) % 4] for c in range(0, 16, 4) for j in range(4)]
        s = [a ^ b for a, b in zip(s, rk[n])]
    return bytes(s)
def cfb(key, iv, d, dec=False):
    out = b""
    for i in range(0, len(d), 16): c = bytes(a ^ b for a, b in zip(d[i:i + 16], aes(key, iv))); out += c; iv = d[i:i + 16] if dec else c
    return out
PSK = {True: (b"SRC3", b"RES3", "ps5", "1.0", "d860e146bdb0bd94b460070bb14fe723", "a83761b527fc076e62433aa701958a85", -45, "464687b349ca8ce859c5270f5d7a69d6"),
       False: (b"SRC2", b"RES2", "ps4", "10.0", "cebcb640080776047b85e85bf3ec9463", "5febfef891b04246a625a87a6bcc4958", 41, "20d66f5904ea7c14e557ffc52e488ac8")}
def regist(ps5, acct, pin, nonce):
    """La demande d'association, et ce qu'il faut pour lire la réponse."""
    _, _, path, ver, k0, k1, off, hk = PSK[ps5]
    k = bytearray(bytes.fromhex(k0)); k[12:] = bytes(a ^ b for a, b in zip(k[12:], int(pin).to_bytes(4, "big"))); k = bytes(k)
    m = bytes(((n ^ s) + off + i) % 256 for i, (n, s) in enumerate(zip(nonce, bytes.fromhex(k1))))
    iv = lambda n: hmac.new(bytes.fromhex(hk), nonce + n.to_bytes(8, "big"), hashlib.sha256).digest()[:16]
    body = b"A" * 199 + m[8:] + b"A" * 194 + m[:8] + b"A" * 71 + cfb(k, iv(0), ("Client-Type: dabfa2ec873de5839bee8d3f4c0239c4282c07c25c6077a2931afcf0adc0d34f\r\nNp-AccountId: %s\r\n" % acct).encode())
    head = "POST /sie/%s/rp/sess/rgst HTTP/1.1\r\n HTTP/1.1\r\nHOST: 10.0.2.15\r\nUser-Agent: remoteplay Windows\r\nConnection: close\r\nContent-Length: %d\r\nRP-Version: %s\r\n\r\n" % (path, len(body), ver)
    return head.encode() + body, k, iv(0)
def ps_find(wait=3, to=None):
    """Consoles allumées ou en repos sur le réseau : [(ip, ps5, allumée, nom)]."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1); s.settimeout(.3); out = {}
    if not to:
        to = {"255.255.255.255"}
        try: to |= {a.rsplit(".", 1)[0] + ".255" for a in socket.gethostbyname_ex(socket.gethostname())[2] if not a.startswith("127.")}
        except OSError: pass
    end = time.time() + wait
    while time.time() < end and not out:
        for a in to:
            for port, v in ((9302, "00030010"), (987, "00020020")):
                try: s.sendto(("SRCH * HTTP/1.1\ndevice-discovery-protocol-version:%s\n" % v).encode(), (a, port))
                except OSError: pass
        stop = time.time() + 1
        while time.time() < stop:
            try: d, w = s.recvfrom(2048)
            except OSError: continue
            t = d.decode("utf-8", "ignore"); c = re.match(r"HTTP/1\.1 (\d+)", t); g = lambda n: (re.search(r"(?mi)^%s:(.*)$" % n, t) or [0, ""])[1].strip()
            if c and c[1] in ("200", "620"): out[w[0]] = (w[0], g("host-type").upper() != "PS4", c[1] == "200", g("host-name")[:40])
    s.close(); return list(out.values())
def ps_join(ip, ps5, name, acct, pin):
    u = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); u.settimeout(1); ok = False
    for _ in range(3):
        try: u.sendto(PSK[ps5][0], (ip, 9295)); ok = u.recv(64)[:4] == PSK[ps5][1]
        except OSError: pass
        if ok: break
    u.close()
    if not ok: raise ValueError("Ta console n'affiche pas de code. Laisse l'écran avec le code à 8 chiffres ouvert, puis réessaie.")
    req, k, iv = regist(ps5, acct, pin, secrets.token_bytes(16)); d = b""
    try:
        with socket.create_connection((ip, 9295), 6) as c:
            c.sendall(req)
            while len(d) < 8192:
                b = c.recv(2048)
                if not b: break
                d += b
                h, sep, rest = d.partition(b"\r\n\r\n"); n = re.search(rb"(?i)content-length: *(\d+)", h)
                if sep and n and len(rest) >= int(n[1]): break
    except OSError: pass
    h, _, rest = d.partition(b"\r\n\r\n")
    if b" 200 " not in h.split(b"\r\n")[0] + b" ": raise ValueError("La console a refusé. Vérifie le code à 8 chiffres et que c'est le bon compte PSN.")
    m = re.search(r"RegistKey: *([0-9a-fA-F]+)", cfb(k, iv, rest, True).decode("latin-1"))
    key = bytes.fromhex(m[1]).rstrip(b"\0").decode("latin-1") if m and len(m[1]) % 2 == 0 else ""
    if not re.fullmatch(r"[0-9a-fA-F]{1,8}", key): raise ValueError("Je n'ai pas compris la réponse de la console. Réessaie.")
    return {"name": name or ("PS5" if ps5 else "PS4"), "ps5": ps5, "key": key.lower(), "ip": ip}
def ps_keep(l):
    try: old = json.loads(cfg["set"].get("ps") or "[]")
    except ValueError: old = []
    cfg["set"]["ps"] = json.dumps(l + [o for o in old if o["ps5"] not in [c["ps5"] for c in l]]); cfg["todo"] = True; save(); push(); ev.put(("fill", None))
def ps_pair(back, pin):
    say_ = lambda t, bad=False: ev.put(("ps", (t, bad)))
    try:
        pin = re.sub(r"\D", "", pin)
        if back.strip(): say_("Je vérifie ton compte PSN…"); cfg["psid"] = psn_account(back); save()
        acct = cfg.get("psid") or (nox_account() if WIN else "")
        if not acct: raise ValueError("Fais d'abord l'étape 1 : connecte-toi à PSN et colle l'adresse.")
        if len(pin) != 8: raise ValueError("Compte PSN reconnu. Il manque le code à 8 chiffres de la console.")
        say_("Je cherche ta console…"); l = [c for c in ps_find(6) if c[2]]
        if not l: raise ValueError("Je ne trouve pas de PlayStation allumée. Allume-la, sur la même box que ce PC.")
        err = None
        for ip, ps5, _, name in l:
            try: ps_keep([ps_join(ip, ps5, name, acct, pin)]); return say_("C'est fait ! Mets la console en mode repos, puis dis « allume ma PlayStation ».")
            except ValueError as e: err = e
        raise err
    except ValueError as e: say_(str(e), True)
    except Exception as e: say_("Ça n'a pas marché (%s)." % type(e).__name__, True)

# ---------- « fais-moi un serveur Discord » : le bot Nora construit tout dans un serveur vide que tu viens de créer ----------
BOTAPI = "https://discord.com/api/v10"; PERMS = sum(1 << b for b in (0, 1, 2, 4, 5, 6, 10, 11, 13, 14, 15, 16, 20, 21, 22, 23, 24, 28, 40))
MEMB = sum(1 << b for b in (0, 6, 10, 11, 14, 15, 16, 20, 21)); MODO = MEMB | sum(1 << b for b in (1, 2, 13, 22, 23, 24, 40))
sv = {"busy": False, "wish": {}}
def bot(m, path, d=None, tok=None):
    for _ in range(8):
        q = urllib.request.Request(BOTAPI + path, json.dumps(d).encode() if d is not None else None, {"Authorization": "Bot " + (tok or cfg.get("bot", "")), "Content-Type": "application/json", "User-Agent": "DiscordBot (https://github.com/matheo7-frz/Nora, %s)" % NAME}, method=m)
        try:
            with urllib.request.urlopen(q, timeout=20) as f: b = f.read(); return json.loads(b) if b else {}
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            try: w = float(json.loads(e.read()).get("retry_after", 2))
            except ValueError: w = 2
            if w > 90: raise ValueError("Discord me demande d'attendre %d minutes avant de continuer." % (w // 60 + 1))
            time.sleep(w + .3)
    raise ValueError("Discord est trop lent, réessaie plus tard.")
def bot_save(t):
    t = re.sub(r"\s", "", t)
    if not t: ev.put(("bot", ("Colle d'abord le jeton du bot.", True))); return False
    try: me = bot("GET", "/oauth2/applications/@me", tok=t)
    except urllib.error.HTTPError: ev.put(("bot", ("Discord refuse ce jeton. Vérifie que tu as copié le jeton de la page « Bot », en entier.", True))); return False
    except Exception: ev.put(("bot", ("Je n'arrive pas à joindre Discord. Vérifie ta connexion et réessaie.", True))); return False
    cfg["bot"], cfg["botid"], cfg["botname"] = t, str(me["id"]), str(me.get("name", "Nora"))[:40]; save(); ev.put(("bot", ("Bot prêt : " + cfg["botname"], False))); return True
STYLES = {
    "stream": {"cats": [["📌 Infos", ["!règles", "!annonces", "!lives-et-vidéos"]], ["💬 Communauté", ["discussion", "présentations", "clips", "memes", "idées"]], ["🎮 Jeux", ["cherche-équipe", "captures"]], ["🔊 Vocal", ["#Salon général", "#Avec les viewers", "#Gaming 1", "#Gaming 2"]]], "roles": [["Streamer", "9b5cff"], ["VIP", "ffb84d"], ["Viewer", "5cc8ff"]]},
    "jeu": {"cats": [["📌 Infos", ["!règles", "!annonces"]], ["💬 Général", ["discussion", "memes", "clips"]], ["🎮 Jeux", ["cherche-équipe", "fortnite", "gta", "minecraft", "autres-jeux"]], ["🔊 Vocal", ["#Salon général", "#Duo", "#Trio", "#Squad"]]], "roles": [["Légende", "ffb84d"], ["Joueur", "5cc8ff"]]},
    "musique": {"cats": [["📌 Infos", ["!règles", "!annonces"]], ["🎧 Musique", ["discussion", "partage-de-sons", "découvertes", "festivals", "mes-créations"]], ["🔊 Vocal", ["#Écoute ensemble", "#Studio", "#Discussion"]]], "roles": [["DJ", "ff4d8d"], ["Mélomane", "9b5cff"]]},
    "amis": {"cats": [["📌 Infos", ["!règles", "!sorties"]], ["💬 Entre nous", ["discussion", "photos", "memes", "films-et-séries"]], ["🔊 Vocal", ["#Salon", "#Gaming", "#Film du soir"]]], "roles": [["Pote", "5cc8ff"]]},
}
def style(th):
    t = " " + unicodedata.normalize("NFD", th.lower()).encode("ascii", "ignore").decode()
    if re.search(r"\b(ami|pote|famill|prive)", t): return STYLES["amis"]
    if re.search(r"\b(musi|hardcore|techno|rap\b|dj\b)", t): return STYLES["musique"]
    if re.search(r"\b(jeu|jou|gam|fortnite|gta|minecraft|warzone)", t): return STYLES["jeu"]
    return STYLES["stream"]
def plan_ok(p, th):
    """On ne garde que des noms propres : l'IA ne choisit jamais les permissions."""
    base = style(th)
    try:
        cats = [[str(c[0]).strip()[:60], [str(x).strip()[:60] for x in c[1] if str(x).strip(" !#")][:10]] for c in p["cats"] if str(c[0]).strip()][:8]
        roles = [[str(r[0]).strip()[:40], str(r[1]).strip("# ").lower()] for r in p["roles"] if str(r[0]).strip()][:8]
        roles = [[n, c if re.fullmatch("[0-9a-f]{6}", c) else "9b5cff"] for n, c in roles if flat(n) not in ("moderateur", "fondateur", "admin", "administrateur")]
        if len([1 for c in cats if c[1]]) < 2: raise ValueError
        return {"cats": cats, "roles": roles, "rules": [str(x).strip()[:300] for x in p.get("rules") or []][:10], "hello": str(p.get("hello") or "")[:600]}
    except (KeyError, IndexError, TypeError, ValueError): return dict(base, rules=[], hello="")
def plan(th, name):
    k = cfg["set"].get("geminiKey", "")
    if not k or not (th or name): return plan_ok({}, th)
    ask = "Prépare un serveur Discord en français. Thème : %s. Nom : %s. Réponds en JSON : {\"cats\":[[\"emoji Nom de catégorie\",[\"!salon-lecture-seule\",\"salon-texte\",\"#Salon vocal\"]]],\"roles\":[[\"Nom\",\"couleur hexadécimale\"]],\"rules\":[\"règle\"],\"hello\":\"message de bienvenue\"}. Un ! devant = tout le monde lit mais n'écrit pas, un # devant = vocal. 4 à 6 catégories, 14 à 24 salons en tout, 3 à 6 rôles sans pouvoir, 6 règles courtes. La première catégorie contient !règles et !annonces. Pas de salon pour l'équipe, je l'ajoute." % (th or "au choix", name or "au choix")
    for md in ("gemini-3.5-flash-lite", "gemini-3.1-flash-lite"):
        try:
            q = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % md, json.dumps({"contents": [{"parts": [{"text": ask}]}], "generationConfig": {"responseMimeType": "application/json"}}).encode(), {"Content-Type": "application/json", "x-goog-api-key": k})
            with urllib.request.urlopen(q, timeout=40) as f: return plan_ok(json.loads(json.loads(f.read())["candidates"][0]["content"]["parts"][0]["text"]), th)
        except Exception: pass
    return plan_ok({}, th)
def build(gid, wish):
    g = bot("GET", "/guilds/%s" % gid); old = bot("GET", "/guilds/%s/channels" % gid)
    # sécurité : seulement un serveur tout neuf, jamais un serveur où il y a déjà du monde ou des salons
    if time.time() - ((int(gid) >> 22) / 1000 + 1420070400) > 86400 or len(old) > 6: raise ValueError("Ce serveur n'est pas tout neuf, alors je n'y touche pas. Crée un serveur vide et réessaie.")
    say_ = lambda t: ev.put(("bot", (t, False)))
    say_("J'imagine ton serveur…"); p = plan(wish.get("theme", ""), wish.get("name", ""))
    if wish.get("name"): bot("PATCH", "/guilds/%s" % gid, {"name": wish["name"][:90]})
    say_("Je crée les rôles…"); every = str(gid); mine = cfg["botid"]
    bot("PATCH", "/guilds/%s/roles/%s" % (gid, every), {"permissions": str(MEMB)})
    # du plus bas au plus haut : un nouveau rôle se place tout en bas, donc on commence par le plus haut
    boss = bot("POST", "/guilds/%s/roles" % gid, {"name": "Fondateur", "color": 0xffb84d, "hoist": True, "permissions": str(MODO)})["id"]
    mod = bot("POST", "/guilds/%s/roles" % gid, {"name": "Modérateur", "color": 0x4ade80, "hoist": True, "permissions": str(MODO)})["id"]
    for n, c in p["roles"]: bot("POST", "/guilds/%s/roles" % gid, {"name": n, "color": int(c, 16), "hoist": True, "permissions": "0"})
    try: bot("PUT", "/guilds/%s/members/%s/roles/%s" % (gid, g["owner_id"], boss))
    except urllib.error.HTTPError: pass
    look, talk_, join = 1 << 10, 1 << 11, 1 << 20
    read = [{"id": every, "type": 0, "allow": "0", "deny": str(talk_)}] + [{"id": r, "type": 0, "allow": str(talk_), "deny": "0"} for r in (boss, mod)] + [{"id": mine, "type": 1, "allow": str(talk_), "deny": "0"}]
    team = [{"id": every, "type": 0, "allow": "0", "deny": str(look | join)}] + [{"id": r, "type": 0, "allow": str(look | join), "deny": "0"} for r in (boss, mod)] + [{"id": mine, "type": 1, "allow": str(look | join), "deny": "0"}]
    free = {0: [c for c in old if c["type"] == 0], 2: [c for c in old if c["type"] == 2]}; total = 0; rules = first = None
    cats = [(c, l, []) for c, l in p["cats"]] + [("🛡️ Équipe", ["discussion-équipe", "#Vocal équipe"], team)]
    for c, l, ow in cats:
        say_("Je crée « %s »…" % c); cid = bot("POST", "/guilds/%s/channels" % gid, {"name": c, "type": 4, "permission_overwrites": ow})["id"]
        for x in l:
            kind = 2 if x[0] == "#" else 0; ro = x[0] == "!"; body = {"name": x.lstrip("!# "), "parent_id": cid, "permission_overwrites": ow or (read if ro else [])}
            # les deux salons de départ sont réutilisés, rien n'est supprimé
            if free[kind] and not ow and not ro: ch = bot("PATCH", "/channels/%s" % free[kind].pop(0)["id"], body)
            else: ch = bot("POST", "/guilds/%s/channels" % gid, dict(body, type=kind))
            total += 1
            if kind == 0 and ro and "gle" in x and not rules: rules = ch["id"]
            if kind == 0 and not ro and not ow and not first: first = ch["id"]
    for c in old:   # les catégories de départ, maintenant vides
        if c["type"] == 4:
            try: bot("DELETE", "/channels/%s" % c["id"])
            except urllib.error.HTTPError: pass
    no = {"parse": []}; rl = p["rules"] or ["Respecte tout le monde.", "Pas d'insultes, de racisme ni de harcèlement.", "Pas de pub sans accord.", "Pas de spam.", "Mets chaque message dans le bon salon.", "Écoute les modérateurs."]
    if rules: bot("POST", "/channels/%s/messages" % rules, {"embeds": [{"title": "Règles du serveur", "description": "\n".join("**%d.** %s" % (i + 1, t) for i, t in enumerate(rl)), "color": 0x9b5cff}], "allowed_mentions": no})
    if first:
        bot("POST", "/channels/%s/messages" % first, {"content": p["hello"] or "Bienvenue sur le serveur ! Passe lire les règles, puis viens dire bonjour ici.", "allowed_mentions": no})
        bot("PATCH", "/guilds/%s" % gid, {"system_channel_id": first})
    return "Ton serveur Discord est prêt : %d salons et %d rôles." % (total, len(p["roles"]) + 2)
def server_start(a=""):
    try: w = json.loads(a) if a else {}
    except ValueError: w = {}
    ev.put(("show", None)); ev.put(("page", "Discord"))
    if not cfg.get("bot"): return "Il me faut d'abord un bot Discord. Regarde sur ton PC, page Discord, on le fait une seule fois."
    if sv["busy"]: return "Je suis déjà en train de faire un serveur."
    sv["wish"] = {k: str(w.get(k) or "")[:300] for k in ("name", "theme")}; ev.put(("wish", sv["wish"])); webbrowser.open("https://discord.com/channels/@me")
    return "Je t'ouvre Discord sur le PC. Crée un serveur vide avec le bouton plus, puis dis-moi : le serveur est créé."
def server_go():
    """Ouvre l'invitation, attend que le bot entre dans un nouveau serveur, puis construit."""
    if not cfg.get("bot"): return "Il me faut d'abord un bot Discord. Regarde sur ton PC, page Discord."
    if sv["busy"]: return "Je suis déjà en train de faire un serveur."
    sv["busy"] = True; wish = dict(sv["wish"])
    def run():
        t, bad = "", False
        try:
            seen = {g["id"] for g in bot("GET", "/users/@me/guilds")}
            webbrowser.open("https://discord.com/oauth2/authorize?" + urllib.parse.urlencode({"client_id": cfg["botid"], "scope": "bot", "permissions": str(PERMS)}))
            ev.put(("bot", ("Dans la page Discord : choisis ton nouveau serveur, puis Autoriser. J'attends…", False))); end = time.time() + 300; new = None
            while not new and time.time() < end: time.sleep(4); new = next((g["id"] for g in bot("GET", "/users/@me/guilds") if g["id"] not in seen), None)
            if not new: raise ValueError("Je n'ai pas été invitée dans un serveur. Recommence quand tu veux.")
            t = build(new, wish); sv["wish"] = {}; webbrowser.open("https://discord.com/channels/" + new)
        except ValueError as e: t, bad = str(e), True
        except urllib.error.HTTPError as e: t, bad = ("Discord a refusé une étape (erreur %d)." % e.code) + (" Le jeton du bot n'est plus bon." if e.code == 401 else ""), True
        except Exception as e: t, bad = "Ça n'a pas marché (%s)." % type(e).__name__, True
        finally: sv["busy"] = False
        ev.put(("bot", (t, bad))); tell({"t": "done", "text": t})
    threading.Thread(target=run, daemon=True).start()
    return "Choisis ton nouveau serveur dans la page Discord et touche Autoriser. Je fais tout le reste."

# ---------- réveil du PC par le réseau : réglages de Windows (demande l'autorisation administrateur) ----------
WOL = r"""$m='@MAC@';$o='@OUT@';$a=Get-NetAdapter -Physical|Where-Object{$_.MacAddress -eq $m}|Select-Object -First 1
if(-not $a){'nocard'|Set-Content $o;exit}
Set-NetAdapterPowerManagement -Name $a.Name -WakeOnMagicPacket Enabled -NoRestart -ErrorAction SilentlyContinue
foreach($k in '*WakeOnMagicPacket','S5WakeOnLan'){Set-NetAdapterAdvancedProperty -Name $a.Name -RegistryKeyword $k -RegistryValue 1 -NoRestart -ErrorAction SilentlyContinue}
powercfg /deviceenablewake $a.InterfaceDescription|Out-Null
Set-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Power' HiberbootEnabled 0 -ErrorAction SilentlyContinue
if((powercfg /devicequery wake_armed) -contains $a.InterfaceDescription){'ok'|Set-Content $o}else{'no'|Set-Content $o}"""
def wol_setup():
    m = cfg["set"].get("mac", ""); out = os.path.join(DIR, "wol.txt"); os.makedirs(DIR, exist_ok=True)
    if not re.fullmatch(r"([0-9A-F]{2}-){5}[0-9A-F]{2}", m): return ev.put(("boot", ("Relie d'abord le téléphone une fois, pour que je connaisse la carte réseau du PC.", True)))
    try: os.remove(out)
    except OSError: pass
    c = "; ".join(l for l in WOL.replace("@MAC@", m).replace("@OUT@", out.replace("'", "''")).splitlines())
    if ctypes.windll.shell32.ShellExecuteW(None, "runas", "powershell.exe", '-NoProfile -WindowStyle Hidden -Command "%s"' % c.replace('"', '\\"'), None, 0) <= 32: return ev.put(("boot", ("Tu as refusé l'autorisation. Je n'ai rien changé.", True)))
    ev.put(("boot", ("Je règle Windows…", False)))
    for _ in range(80):
        time.sleep(.5)
        if os.path.exists(out): time.sleep(.3); r = open(out, encoding="utf-8-sig", errors="ignore").read().strip(); break
    else: r = ""
    ev.put(("boot", {"ok": ("C'est réglé. Redémarre le PC une fois, éteins-le, puis dis « allume mon PC ».", False), "no": ("Windows a refusé le réveil par le réseau pour cette carte. Mets plutôt le PC en veille : « mets mon PC en veille ».", True), "nocard": ("Je ne trouve pas la carte réseau du PC.", True)}.get(r, ("Je n'ai pas eu de réponse de Windows. Réessaie.", True))))

# ---------- mises à jour automatiques ----------
def check():
    """Cherche une version plus récente sur GitHub. Renvoie ce qui s'est passé, en une phrase."""
    if cabling.locked(): return "J'attends la fin de l'installation du module."
    v = json.loads(http(UPDATE + "version.json?t=%d" % time.time()))
    if v["code"] <= CODE: return "Nora est à jour (version %s)." % NAME
    b = http(UPDATE + "Nora.pyw?t=%d" % time.time())
    if hashlib.sha256(b).hexdigest() != v["pcSha"]: return "La version %s arrive. Réessaie dans 5 minutes." % v["name"]
    ast.parse(b.decode("utf-8")); me = os.path.abspath(__file__)
    with open(me + ".new", "wb") as f: f.write(b)
    os.replace(me + ".new", me); ev.put(("restart", v["name"])); return "J'installe la version %s et je redémarre…" % v["name"]
def update(loud=False):
    while True:
        try: t = check()
        except Exception as e: t = "Je n'ai pas pu vérifier les mises à jour (%s)." % str(e)[:80]
        if loud or "installe la version" in t: ev.put(("note", t))
        if loud: return
        time.sleep(20 * 60)

# ---------- SoundCloud : ton profil suffit, pas besoin de mot de passe ----------
def sc_name(t):
    m = re.search(r"soundcloud\.com/([A-Za-z0-9_-]{2,60})/?(?:[?#].*)?$", t.strip()) or re.fullmatch(r"@?([A-Za-z0-9_-]{2,60})", t.strip())
    return m.group(1) if m and m.group(1).lower() not in ("you", "discover", "feed", "search", "signin", "upload", "stream", "settings", "messages", "pages", "charts") else ""
def sc_check(n):
    try:
        t = re.search(r'property="og:title" content="([^"]+)"', http("https://soundcloud.com/" + n, head={"User-Agent": "Mozilla/5.0"}).decode("utf-8", "ignore"))
        cfg["set"]["scUser"] = n; save(); push(); ev.put(("fill", None)); ev.put(("note", "SoundCloud est connecté : " + (t.group(1) if t else n)))
    except Exception: ev.put(("bad", "Je ne trouve pas le profil SoundCloud « %s »." % n))

def solo():
    """Une seule Nora à la fois. Une deuxième passe son message à la première."""
    url = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].startswith("discord-") else "show"
    s = socket.socket()
    for _ in range(8 if "--again" in sys.argv else 1):
        try: s.bind(("127.0.0.1", SOLO)); break
        except OSError:
            if "--again" in sys.argv: time.sleep(.5)
    else:
        try:
            with socket.create_connection(("127.0.0.1", SOLO), 3) as c: c.sendall(url.encode())
        except OSError: pass
        return None
    s.listen(4)
    def serve():
        while True:
            c, _ = s.accept()
            try: c.settimeout(3); m = c.recv(4000).decode("utf-8", "ignore")
            except OSError: m = ""
            c.close(); ev.put(("show", None))
            if m.startswith("discord-"): threading.Thread(target=discord_done, args=(m,), daemon=True).start()
    threading.Thread(target=serve, daemon=True).start(); return s

# ---------- fenêtre ----------
def main():
    if WIN: ctypes.windll.kernel32.SetErrorMode(0x8003)  # pas de fenêtre d'erreur Windows pour adb
    keep = solo()
    if not keep: return
    import tkinter as tk
    from tkinter import ttk
    if WIN:
        try: ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("math0235.nora"); ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception: pass
    BG, CARD, INK, DIM, AMB, MINT, RED = "#0b0910", "#17131f", "#f2ecfa", "#a398b3", "#c58bff", "#7fe0d0", "#ff8a75"
    r = tk.Tk(); r.title("Nora"); r.configure(bg=BG); r.resizable(False, False); z = r.winfo_fpixels("1i") / 96
    px = lambda n: int(n * z); F = lambda s, b="normal": ("Segoe UI", s, b)
    st = ttk.Style(); st.theme_use("clam"); st.configure("TCombobox", fieldbackground=CARD, background=CARD, foreground=INK, arrowcolor=AMB, bordercolor="#352c45", lightcolor=CARD, darkcolor=CARD, padding=px(5))
    st.map("TCombobox", fieldbackground=[("readonly", CARD)], foreground=[("readonly", INK)], selectbackground=[("readonly", CARD)], selectforeground=[("readonly", INK)])
    for k, v in (("background", CARD), ("foreground", INK), ("selectBackground", AMB), ("selectForeground", "#160a24")): r.option_add("*TCombobox*Listbox." + k, v)
    def button(p, t, c, main=False): return tk.Button(p, text=t, command=c, font=F(10, "bold" if main else "normal"), bg=AMB if main else CARD, fg="#160a24" if main else INK, activebackground="#d6adff" if main else "#221b2e", activeforeground="#160a24" if main else INK, relief="flat", bd=0, padx=px(14), pady=px(7), cursor="hand2")
    top = tk.Frame(r, bg=BG); top.pack(fill="x", padx=px(24), pady=(px(18), px(4)))
    logo = tk.PhotoImage(data=LOGO); r.iconphoto(True, logo); small = logo.subsample(2) if z < 1.4 else logo
    tk.Label(top, image=small, bg=BG, bd=0).pack(side="left")
    tt = tk.Frame(top, bg=BG); tt.pack(side="left", padx=px(14)); tk.Label(tt, text="Nora", font=F(19, "bold"), bg=BG, fg=INK).pack(anchor="w")
    state = tk.Label(tt, text="Je cherche ton téléphone…", font=F(10), bg=BG, fg=DIM); state.pack(anchor="w")
    note = tk.Label(r, text="", font=F(10), bg=BG, fg=AMB, wraplength=px(440), justify="left"); note.pack(fill="x", padx=px(24)); note.configure(anchor="w")

    pair = tk.Frame(r, bg=CARD); tk.Label(pair, text="Relie ton téléphone", font=F(13, "bold"), bg=CARD, fg=INK).pack(anchor="w", padx=px(16), pady=(px(12), 0))
    tk.Label(pair, text="Ouvre Nora sur le téléphone, sur le wifi de la maison. Tape ici le code affiché.", font=F(10), bg=CARD, fg=DIM, wraplength=px(400), justify="left").pack(anchor="w", padx=px(16), pady=px(4))
    def entry(p, w=30, show=""): return tk.Entry(p, font=F(11), width=w, show=show, bg="#0e0b14", fg=INK, insertbackground=AMB, relief="flat", highlightthickness=1, highlightbackground="#352c45", highlightcolor=AMB)
    pr = tk.Frame(pair, bg=CARD); pr.pack(anchor="w", padx=px(16), pady=(0, px(6))); code = entry(pr, 14); code.pack(side="left", ipady=px(6))
    pi = tk.Frame(pair, bg=CARD); pi.pack(anchor="w", padx=px(16), pady=(0, px(12))); tk.Label(pi, text="Adresse du téléphone, seulement si je ne le trouve pas :", font=F(9), bg=CARD, fg=DIM).pack(side="left"); addr = entry(pi, 14); addr.pack(side="left", padx=px(6), ipady=px(3))
    def do_pair(*_):
        c = re.sub(r"[^A-Z0-9]", "", code.get().upper()); a = addr.get().strip()
        if len(c) != 8: return say("Le code fait 8 lettres et chiffres.", RED)
        say("Je cherche ton téléphone…")
        def go():
            err = "Je ne trouve pas ton téléphone. Vérifie qu'il est sur le wifi de la maison et que Nora est ouverte."
            for ip in ([a] if a else find()):
                try: l = Link(ip, c); time.sleep(.3); l.close(); ev.put(("note", "C'est relié !")); wake_loop.set(); return
                except Refused as e: err = str(e)
                except Exception: pass
            ev.put(("bad", err))
        threading.Thread(target=go, daemon=True).start()
    button(pr, "Relier", do_pair, True).pack(side="left", padx=px(8)); code.bind("<Return>", do_pair)

    # trois pages : parler, réglages, ce qu'elle peut faire
    bar = tk.Frame(r, bg=BG); bar.pack(fill="x", padx=px(24), pady=(px(8), 0)); body = tk.Frame(r, bg=BG); body.pack(fill="x"); body.columnconfigure(0, weight=1); pages, tabs = {}, {}
    def tab(n):
        for k in pages: tabs[k].config(fg=AMB if k == n else DIM, font=F(11, "bold" if k == n else "normal"))
        pages[n].tkraise()
    for n in ("Parler", "Réglages", "Applis", "Modes", "Allumer", "Discord", "Messages", "Droits"):
        pages[n] = tk.Frame(body, bg=BG); pages[n].grid(row=0, column=0, sticky="nsew")
        tabs[n] = tk.Button(bar, text=n, command=lambda n=n: tab(n), bg=BG, activebackground=BG, activeforeground=AMB, relief="flat", bd=0, cursor="hand2", highlightthickness=0); tabs[n].pack(side="left", padx=(0, px(2)), pady=px(4))
    talk = pages["Parler"]; tk.Label(talk, text="Écris ce que tu dirais à Nora. C'est ton téléphone qui le fait.", font=F(10), bg=BG, fg=DIM).pack(anchor="w", padx=px(24), pady=(px(12), px(6)))
    tr = tk.Frame(talk, bg=BG); tr.pack(fill="x", padx=px(24)); ask = entry(tr); ask.pack(side="left", fill="x", expand=True, ipady=px(6))
    def show_all():
        w = tk.Toplevel(r); w.title("Tout ce que Nora sait faire"); w.configure(bg=BG); x = tk.Text(w, width=96, height=34, font=F(10), bg=BG, fg=INK, relief="flat", wrap="word", padx=px(18), pady=px(14), highlightthickness=0, spacing1=px(3)); x.pack(side="left", fill="both", expand=True); sb = tk.Scrollbar(w, command=x.yview); sb.pack(side="right", fill="y"); x.config(yscrollcommand=sb.set)
        x.tag_config("t", foreground=AMB, font=F(12, "bold"))
        for l in ALL.split("\n"): x.insert("end", l + "\n", "t" if l.isupper() else "")
        x.config(state="disabled")
    def show_fails():
        w = tk.Toplevel(r); w.title("Ce que Nora a raté"); w.configure(bg=BG); l = cfg.get("fails") or []; txt = "Nora %s, ce qu'elle a raté :\n\n" % NAME + "\n".join("%s (%s)  J'ai dit : %s\n          Elle a répondu : %s" % tuple(x) for x in reversed(l)) if l else "Rien pour l'instant. Tant mieux !"
        tk.Label(w, text="Ces lignes restent sur ton PC. Relis-les avant de les envoyer : tes phrases y sont écrites.", font=F(10), bg=BG, fg=DIM).pack(anchor="w", padx=px(18), pady=(px(12), 0))
        x = tk.Text(w, width=88, height=22, font=F(10), bg=BG, fg=INK, relief="flat", wrap="word", padx=px(18), pady=px(10), highlightthickness=0); x.pack(fill="both", expand=True); x.insert("end", txt); x.config(state="disabled"); b = tk.Frame(w, bg=BG); b.pack(anchor="w", padx=px(18), pady=px(12))
        def cp(): r.clipboard_clear(); r.clipboard_append(txt); say("C'est copié. Colle-le à Claude.")
        def rm(): cfg["fails"] = []; save(); w.destroy()
        button(b, "Copier pour Claude", cp, True).pack(side="left", padx=(0, px(8))); button(b, "Tout effacer", rm).pack(side="left")
    hb = tk.Frame(talk, bg=BG); hb.pack(anchor="w", padx=px(24), pady=(px(8), 0)); button(hb, "Tout ce que Nora sait faire", show_all).pack(side="left", padx=(0, px(8))); button(hb, "Ce qu'elle a raté", show_fails).pack(side="left")
    out = tk.Text(talk, height=9, width=20, font=F(11), bg=CARD, fg=INK, relief="flat", wrap="word", padx=px(14), pady=px(10), highlightthickness=0, state="disabled"); out.tag_config("moi", foreground=DIM); out.tag_config("nora", foreground=INK)
    def wrote(who, t): out.config(state="normal"); out.insert("end", ("Toi : " if who == "moi" else "Nora : ") + t + "\n", who); out.see("end"); out.config(state="disabled")
    def order(t):
        t = t.strip()
        if not t: return
        wrote("moi", t); ask.delete(0, "end")
        if not tell({"t": "do", "text": t}): wrote("nora", "Ton téléphone n'est pas relié. Ouvre Nora dessus.")
    button(tr, "Envoyer", lambda: order(ask.get()), True).pack(side="left", padx=(px(8), 0)); ask.bind("<Return>", lambda e: order(ask.get()))
    qk = tk.Frame(talk, bg=BG); qk.pack(fill="x", padx=px(24), pady=px(10))
    for i, (t, o) in enumerate((("Allumer la lampe", "allume la lampe"), ("Éteindre la lampe", "éteins la lampe"), ("Mettre mes likes", "mets mes likes"), ("Son suivant", "suivante"), ("Stop", "stop"), ("Plus fort", "monte le son"), ("Moins fort", "baisse le son"), ("Batterie", "niveau de batterie"))):
        button(qk, t, lambda o=o: order(o)).grid(row=i // 4, column=i % 4, sticky="ew", padx=(0, px(6)), pady=px(3)); qk.columnconfigure(i % 4, weight=1)
    out.pack(fill="both", expand=True, padx=px(24), pady=(0, px(8)))
    area = lambda p, h: tk.Text(p, height=h, width=20, font=F(11), bg="#0e0b14", fg=INK, insertbackground=AMB, relief="flat", padx=px(10), pady=px(8), highlightthickness=1, highlightbackground="#352c45", highlightcolor=AMB)
    hint = lambda p, t, y=12: tk.Label(p, text=t, font=F(10), bg=BG, fg=DIM, wraplength=px(500), justify="left").pack(anchor="w", padx=px(24), pady=(px(y), px(4)))
    box = lambda p, t, v: tk.Checkbutton(p, text=t, variable=v, font=F(10), bg=BG, fg=INK, selectcolor=CARD, activebackground=BG, activeforeground=INK, relief="flat", highlightthickness=0).pack(anchor="w", padx=px(20))
    ap = pages["Applis"]; hint(ap, "Nora trouve toute seule les applis et les jeux du téléphone et du PC, .exe compris. Si elle comprend mal un nom, apprends-le ici : ce qu'elle entend = le vrai nom.")
    hint(ap, "Exemple :  fixera = FLIXORA", 2); al = area(ap, 10); al.pack(fill="x", padx=px(24), pady=(0, px(8)))
    def browse():
        from tkinter import filedialog, simpledialog
        f = filedialog.askopenfilename(parent=r, title="Choisis le programme", filetypes=[("Programmes", "*.exe *.lnk *.url *.bat *.jar *.pyw"), ("Tout", "*.*")])
        n = f and simpledialog.askstring("Nora", "Comment tu l'appelles à voix haute ?", parent=r, initialvalue=os.path.splitext(os.path.basename(f))[0])
        if n: al.insert("end", ("" if al.get("1.0", "end").strip() == "" else "\n") + "%s = %s" % (n.replace("=", " "), os.path.normpath(f))); send()
    button(ap, "Choisir un programme sur ce PC", browse).pack(anchor="w", padx=px(24))
    md = pages["Modes"]; hint(md, "Un mode ouvre plusieurs choses d'un coup sur le PC. Dis « mets-moi en mode travail ». Un mode par ligne : son nom = ce qu'il ouvre, séparé par des virgules.")
    hint(md, "Tu peux mettre une appli, un site (lesoir.be), un programme .exe, ou un ordre comme « mets Angerfist ».", 2); mo = area(md, 8); mo.pack(fill="x", padx=px(24), pady=(0, px(8)))
    def add_prog():
        from tkinter import filedialog, simpledialog
        f = filedialog.askopenfilename(parent=r, title="Choisis le programme", filetypes=[("Programmes", "*.exe *.lnk *.url *.bat *.jar *.pyw"), ("Tout", "*.*")])
        n = f and simpledialog.askstring("Nora", "Dans quel mode ?", parent=r, initialvalue="travail")
        if not n: return
        f = os.path.normpath(f); L = [l for l in mo.get("1.0", "end").splitlines() if l.strip()]
        if "," in f: return say("Le chemin de ce programme contient une virgule. Renomme-le, ou ajoute-le d'abord dans Applis.", RED)
        for i, l in enumerate(L):
            if flat(l.split("=")[0]) == flat(n): L[i] = l.rstrip(" ,") + (", " if l.partition("=")[2].strip() else " ") + f; break
        else: L.append("%s = %s" % (n.replace("=", " ").strip(), f))
        mo.delete("1.0", "end"); mo.insert("1.0", "\n".join(L)); send()
    def try_mode():
        i = mo.index("insert").split(".")[0]; l = mo.get(i + ".0", i + ".end") or mo.get("1.0", "1.end")
        if "=" in l: send(); order("mode " + l.split("=")[0].strip()); tab("Parler")
    mb = tk.Frame(md, bg=BG); mb.pack(anchor="w", padx=px(24)); button(mb, "Ajouter un programme", add_prog).pack(side="left"); button(mb, "Essayer le mode de cette ligne", try_mode).pack(side="left", padx=px(8))
    hint(md, "À la voix : « ajoute Spotify au mode travail », « enlève Discord du mode travail ».", 8)
    on = pages["Allumer"]; tk.Label(on, text="PlayStation", font=F(12, "bold"), bg=BG, fg=INK).pack(anchor="w", padx=px(24), pady=(px(12), 0))
    psl = tk.Label(on, text="Pas connectée", font=F(10), bg=BG, fg=DIM, wraplength=px(500), justify="left"); psl.pack(anchor="w", padx=px(24), pady=px(4))
    pf = tk.Frame(on, bg=BG); pf.pack(anchor="w", padx=px(24)); pse = entry(pf, 34); psc = entry(pf, 12)
    lab = lambda t, n: tk.Label(pf, text=t, font=F(10), bg=BG, fg=INK).grid(row=n, column=0, sticky="w", pady=px(4), padx=(0, px(12)))
    lab("1. Ton compte", 0); button(pf, "Se connecter à PSN", lambda: webbrowser.open(psn_page())).grid(row=0, column=1, sticky="w")
    lab("2. Adresse de la page « redirect »", 1); pse.grid(row=1, column=1, sticky="w", ipady=px(3)); lab("3. Code à 8 chiffres de la console", 2); psc.grid(row=2, column=1, sticky="w", ipady=px(3))
    def ps_go(): threading.Thread(target=ps_pair, args=(pse.get(), psc.get()), daemon=True).start(); pse.delete(0, "end")
    button(on, "Associer ma PlayStation", ps_go, True).pack(anchor="w", padx=px(24), pady=(px(6), 0))
    hint(on, "Code : sur la PS5, Paramètres > Système > Utilisation à distance > Associer un appareil. Pour le réveil : Système > Économie d'énergie > Fonctions disponibles en mode repos, active « Rester connecté à Internet » et « Activer la PS5 depuis le réseau ».", 6)
    tk.Label(on, text="Ce PC", font=F(12, "bold"), bg=BG, fg=INK).pack(anchor="w", padx=px(24), pady=(px(14), 0))
    bl = tk.Label(on, text="Prépare Windows à se réveiller quand Nora l'appelle. Ça active le réveil par le réseau sur ta carte et désactive le démarrage rapide de Windows. Le BIOS n'est pas touché.", font=F(10), bg=BG, fg=DIM, wraplength=px(500), justify="left"); bl.pack(anchor="w", padx=px(24), pady=px(4))
    button(on, "Préparer le réveil du PC", lambda: WIN and threading.Thread(target=wol_setup, daemon=True).start(), True).pack(anchor="w", padx=px(24))
    hint(on, "Certains PC refusent de s'allumer quand ils sont complètement éteints. Dans ce cas, dis « mets mon PC en veille » au lieu de l'éteindre.", 6)
    dsPage = pages["Discord"]; tk.Label(dsPage, text="Créer un serveur Discord", font=F(12, "bold"), bg=BG, fg=INK).pack(anchor="w", padx=px(24), pady=(px(12), 0))
    dsMsg = tk.Label(dsPage, text="Bot prêt : " + cfg.get("botname", "Nora") if cfg.get("bot") else "Pas encore de bot. À faire une seule fois, en bas de la page.", font=F(10), bg=BG, fg=MINT if cfg.get("bot") else DIM, wraplength=px(500), justify="left"); dsMsg.pack(anchor="w", padx=px(24), pady=px(4))
    dsForm = tk.Frame(dsPage, bg=BG); dsForm.pack(anchor="w", padx=px(24)); dsName = entry(dsForm, 26); dsTheme = entry(dsForm, 26)
    for i, (t, w) in enumerate((("Nom du serveur", dsName), ("Thème", dsTheme))): tk.Label(dsForm, text=t, font=F(10), bg=BG, fg=INK).grid(row=i, column=0, sticky="w", pady=px(4), padx=(0, px(12))); w.grid(row=i, column=1, sticky="w", ipady=px(3))
    dsBtns = tk.Frame(dsPage, bg=BG); dsBtns.pack(anchor="w", padx=px(24), pady=(px(8), 0))
    def sv_go(): sv["wish"] = {"name": dsName.get().strip()[:90], "theme": dsTheme.get().strip()[:300]}; k = dsTok.get().strip(); dsTok.delete(0, "end"); dsMsg.config(text="Je vérifie…", fg=AMB); threading.Thread(target=sv_run, args=(k,), daemon=True).start()
    def sv_run(k):   # un jeton encore dans la case est enregistré d'abord
        if k and not bot_save(k): return
        t = server_go(); ev.put(("bot", (t, not cfg.get("bot"))))
    button(dsBtns, "1. Ouvrir Discord", lambda: webbrowser.open("https://discord.com/channels/@me")).pack(side="left", padx=(0, px(8))); button(dsBtns, "2. Serveur vide créé : construis-le", sv_go, True).pack(side="left")
    hint(dsPage, "Dans Discord : bouton +, « Créer le mien », puis Créer. Ensuite clique sur 2, choisis ce serveur et touche Autoriser. Nora fait les salons, les rôles, les permissions et les règles. Elle ne touche jamais à un ancien serveur.", 6)
    tk.Label(dsPage, text="Le bot (une seule fois)", font=F(12, "bold"), bg=BG, fg=INK).pack(anchor="w", padx=px(24), pady=(px(14), 0))
    dsRow = tk.Frame(dsPage, bg=BG); dsRow.pack(anchor="w", padx=px(24), pady=px(6)); dsTok = entry(dsRow, 26, "•"); dsTok.bind("<Return>", lambda e: bt_ok()); dsTok.pack(side="left", ipady=px(4), padx=(0, px(8)))
    def bt_ok(): threading.Thread(target=bot_save, args=(dsTok.get(),), daemon=True).start(); dsTok.delete(0, "end")
    button(dsRow, "Enregistrer", bt_ok, True).pack(side="left", padx=(0, px(8))); button(dsRow, "Ouvrir la page du bot", lambda: webbrowser.open("https://discord.com/developers/applications/%s/bot" % DISCORD_ID)).pack(side="left")
    hint(dsPage, "Sur cette page, touche « Réinitialiser le jeton », copie-le et colle-le ici. Il reste chiffré sur ce PC. Ne le montre à personne, même pas en photo.", 4)
    ms = pages["Messages"]; mst = tk.Label(ms, text="Module pas encore installé", font=F(12, "bold"), bg=BG, fg=INK); mst.pack(anchor="w", padx=px(24), pady=(px(12), 0))
    hint(ms, "Pour lire tes messages et annoncer tes appels, et appuyer sur les boutons, il faut deux petits modules. Le plus simple se fait sur le téléphone, sans rien ici : ouvre Nora et touche « Installer mes mains », en haut. Les boutons en dessous servent seulement si ça ne marche pas.", 4)
    cb = tk.Label(ms, text="Ça autorise Nora à : lire les notifications, voir l'écran et appuyer sur les boutons quand tu le demandes (jamais dans les banques, paiements et réglages), ouvrir une appli quand elle n'est pas à l'écran, et rester active en veille.", font=F(10), bg=BG, fg=DIM, wraplength=px(500), justify="left"); cb.pack(anchor="w", padx=px(24), pady=(0, px(6)))
    def by_code():
        if cabling.locked(): return cb.config(text="Une installation est déjà en cours, attends un peu.", fg=AMB)
        nm, pw = "nora-" + secrets.token_hex(3), secrets.token_hex(5); g = qr("WIFI:T:ADB;S:%s;P:%s;;" % (nm, pw)); qr_stop.clear(); tell({"t": "dev"})
        w = qrw[0] = tk.Toplevel(r); w.title("Installer les mains de Nora"); w.configure(bg=BG); w.attributes("-topmost", True); z = px(9); q = 4
        tk.Label(w, text="Vise ce QR code avec ton téléphone", font=F(15, "bold"), bg=BG, fg=INK).pack(padx=px(28), pady=(px(18), px(4)))
        tk.Label(w, text="1. Sur le téléphone, ouvre « Débogage sans fil » et active-le.\n2. Touche « Associer l'appareil avec un code QR ».\n3. Vise ce carré. C'est tout.", font=F(11), bg=BG, fg=INK, justify="left").pack(padx=px(28), pady=(0, px(10)))
        c = tk.Canvas(w, width=(29 + 2 * q) * z, height=(29 + 2 * q) * z, bg="#ffffff", highlightthickness=0); c.pack(padx=px(28))
        for y, l in enumerate(g):
            for x, v in enumerate(l):
                if v: c.create_rectangle((x + q) * z, (y + q) * z, (x + q + 1) * z, (y + q + 1) * z, fill="#000000", width=0)
        qrl[0] = tk.Label(w, text="J'attends ton téléphone…", font=F(11, "bold"), bg=BG, fg=AMB, wraplength=px(330)); qrl[0].pack(padx=px(28), pady=px(14))
        def bye(): qr_stop.set(); w.destroy()
        w.protocol("WM_DELETE_WINDOW", bye); threading.Thread(target=cable, args=(("qr", nm, pw),), daemon=True).start()
    qrw, qrl = [None], [None]
    button(ms, "Installer avec un QR code", by_code, True).pack(anchor="w", padx=px(24), pady=(0, px(8)))
    button(ms, "Installer par câble", lambda: threading.Thread(target=cable, daemon=True).start()).pack(anchor="w", padx=px(24), pady=(0, px(8)))
    wf = tk.Frame(ms, bg=BG); wf.pack(fill="x", padx=px(24), pady=(0, px(2)))
    tk.Label(wf, text="Adresse", font=F(10), bg=BG, fg=DIM).pack(side="left"); wa = entry(wf, 21); wa.pack(side="left", padx=px(6), ipady=px(4)); tk.Label(wf, text="Code", font=F(10), bg=BG, fg=DIM).pack(side="left"); wc = entry(wf, 8); wc.pack(side="left", padx=px(6), ipady=px(4))
    def by_air():
        a, c = re.sub(r"\s", "", wa.get()), re.sub(r"\D", "", wc.get())
        if re.fullmatch(r"\d{5}", a) and cfg.get("ip"): a = "%s:%s" % (cfg["ip"], a)
        cb.config(text="Je commence…", fg=AMB)
        if not a and len(c) == 6: return threading.Thread(target=cable, args=(("", c),), daemon=True).start()
        if not re.fullmatch(r"\d+\.\d+\.\d+\.\d+:\d+", a): return cb.config(text="L'adresse ressemble à 192.168.1.20:37123, avec les deux-points et le numéro à la fin.", fg=RED)
        if c and len(c) != 6: return cb.config(text="Le code fait 6 chiffres.", fg=RED)
        threading.Thread(target=cable, args=((a, c),), daemon=True).start()
    button(wf, "Installer par wifi", by_air).pack(side="left")
    hint(ms, "Autre façon : « Associer avec un code » sur le téléphone, tape seulement le code à 6 chiffres et laisse Adresse vide.", 2)
    M = {}
    for k, t, d in (("readMsgs", "Lire mes messages à voix haute", 1), ("readCalls", "Dire qui m'appelle", 1), ("dnd", "Se taire quand le téléphone est en « Ne pas déranger »", 0)): M[k] = tk.IntVar(value=d); box(ms, t, M[k])
    hint(ms, "Applis à ne pas lire, séparées par une virgule :", 8); sk = entry(ms); sk.pack(fill="x", padx=px(24), ipady=px(5))
    can = pages["Droits"]; tk.Label(can, text="Décoche ce que tu ne veux pas.", font=F(10), bg=BG, fg=DIM).pack(anchor="w", padx=px(24), pady=(px(12), px(4))); NO = {}
    for k, t in (("torch", "Allumer la lampe torche"), ("apps", "Ouvrir des applis (Facebook, Snap, TikTok…)"), ("music", "Mettre de la musique SoundCloud"), ("msg", "Préparer des SMS et des appels"), ("pc", "Allumer, éteindre et commander ce PC"), ("ai", "Répondre aux questions avec l'IA")):
        NO[k] = tk.IntVar(value=1); tk.Checkbutton(can, text=t, variable=NO[k], font=F(10), bg=BG, fg=INK, selectcolor=CARD, activebackground=BG, activeforeground=INK, relief="flat", highlightthickness=0).pack(anchor="w", padx=px(20))
    tk.Label(can, text="Tes contacts, un par ligne. Exemple :  maman = 0470 12 34 56, snap son_pseudo, insta son_pseudo", font=F(10), bg=BG, fg=DIM).pack(anchor="w", padx=px(24), pady=(px(12), px(4)))
    ct = tk.Text(can, height=7, width=20, font=F(11), bg="#0e0b14", fg=INK, insertbackground=AMB, relief="flat", padx=px(10), pady=px(8), highlightthickness=1, highlightbackground="#352c45", highlightcolor=AMB); ct.pack(fill="x", padx=px(24), pady=(0, px(8)))
    page = pages["Réglages"]; form = tk.Frame(page, bg=BG); form.pack(fill="x", padx=px(24), pady=px(8)); form.columnconfigure(1, weight=1); W = {}; row = [0]
    def line(t, w, extra=None):
        tk.Label(form, text=t, font=F(10), bg=BG, fg=DIM).grid(row=row[0], column=0, sticky="w", pady=px(5), padx=(0, px(14))); w.grid(row=row[0], column=1, sticky="ew", ipady=px(4) if isinstance(w, tk.Entry) else 0)
        if extra: extra.grid(row=row[0], column=2, padx=(px(8), 0), sticky="ew")
        row[0] += 1
    def combo(k, opts): c = ttk.Combobox(form, state="readonly", font=F(10), values=[o[1] for o in opts], width=30); c.opts = opts; W[k] = c; return c
    line("Cerveau", combo("ai", [("gemini", "Gemini (gratuit)"), ("claude", "Claude (payant)")]))
    for k, t, u in (("geminiKey", "Clé Gemini", "https://aistudio.google.com/apikey"), ("claudeKey", "Clé Claude", "https://platform.claude.com/settings/keys")):
        W[k] = entry(form, show="•"); line(t, W[k], button(form, "Obtenir", lambda u=u: webbrowser.open(u)))
    line("Voix", combo("voice", []), button(form, "Tester", lambda: (collect(), push() and tell({"t": "say", "text": "Salut, moi c'est Nora."}))))
    line("Vitesse", combo("rate", [("0.85", "Lente"), ("1", "Normale"), ("1.15", "Rapide")]))
    line("Me laisse parler", combo("pause", [("1000", "Un peu (1 seconde)"), ("1700", "Normal (1,7 seconde)"), ("2600", "Longtemps (2,6 secondes)"), ("4000", "Très longtemps (4 secondes)")]))
    W["city"] = entry(form); line("Ville pour la météo", W["city"]); W["taste"] = entry(form); line("Musique par défaut", W["taste"])
    dn = tk.Label(form, font=F(10), bg=BG, fg=INK, anchor="w"); line("Discord", dn, button(form, "Connecter", lambda: (say("Dans ton navigateur : touche Autoriser, puis accepte d'ouvrir Nora."), discord_start())))
    sn = tk.Label(form, font=F(10), bg=BG, fg=INK, anchor="w"); watch = [0]
    def sc_go():
        try: old = r.clipboard_get()
        except tk.TclError: old = ""
        webbrowser.open("https://soundcloud.com/you"); watch[0] = time.time() + 180
        say("Dans ton navigateur, connecte-toi à SoundCloud, ouvre ton profil et copie l'adresse de la page (Ctrl+L puis Ctrl+C). Je la prends toute seule.")
        def look():
            if time.time() > watch[0]: return
            try: c = r.clipboard_get()
            except tk.TclError: c = ""
            if c != old and "soundcloud.com/" in c and sc_name(c): watch[0] = 0; say("Je vérifie…"); threading.Thread(target=sc_check, args=(sc_name(c),), daemon=True).start(); return
            r.after(500, look)
        look()
    line("SoundCloud", sn, button(form, "Connecter", sc_go))
    ck = tk.Frame(page, bg=BG); ck.pack(fill="x", padx=px(20)); C = {}
    def check(t, var, cmd=None): tk.Checkbutton(ck, text=t, variable=var, command=cmd, font=F(10), bg=BG, fg=INK, selectcolor=CARD, activebackground=BG, activeforeground=INK, relief="flat", highlightthickness=0).pack(anchor="w")
    for k, t in (("hot", "Répondre à « Dis Nora »"), ("always", "Écouter même quand l'écran du téléphone est éteint"), ("askWhere", "Demander « Sur PC ou sur mobile ? » quand les deux sont possibles")): C[k] = tk.IntVar(value=1); check(t, C[k])
    auto = tk.IntVar(value=0)
    def reg(write=None):
        if not WIN: return 0
        import winreg
        with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_ALL_ACCESS) as k:
            try:
                if write is None: winreg.QueryValueEx(k, "Nora"); return 1
                winreg.SetValueEx(k, "Nora", 0, 1, '"%s" "%s" --quiet' % (pythonw(), os.path.abspath(__file__))) if write else winreg.DeleteValue(k, "Nora")
            except OSError: return 0
    check("Démarrer Nora avec Windows", auto, lambda: reg(auto.get())); auto.set(reg() or 0)
    def collect():
        s = cfg["set"]
        for k, w in W.items():
            if isinstance(w, ttk.Combobox):
                i = w.current()
                if i >= 0: s[k] = w.opts[i][0]
            else: s[k] = w.get().strip()
        for k, v in C.items(): s[k] = str(v.get())
        s["no"] = ",".join(k for k, v in NO.items() if not v.get()); s["contacts"] = ct.get("1.0", "end").strip(); s["alias"] = al.get("1.0", "end").strip(); s["modes"] = mo.get("1.0", "end").strip() or "travail = "; s["skipApps"] = sk.get().strip(); s["skipSet"] = "1"
        for k, v in M.items(): s[k] = str(v.get())
        cfg["todo"] = True; save()
    def fill():
        s = cfg["set"]; vs = cfg.get("voices") or []; W["voice"].opts = [(v, "Voix %d%s" % (i + 1, " (internet)" if "network" in v else "")) for i, v in enumerate(vs)]; W["voice"]["values"] = [o[1] for o in W["voice"].opts]
        for k, w in W.items():
            v = s.get(k) or {"ai": "gemini", "rate": "1", "pause": "1700", "city": "Couvin", "taste": "hardcore"}.get(k, "")
            if isinstance(w, ttk.Combobox):
                ks = [o[0] for o in w.opts]
                if v in ks: w.current(ks.index(v))
            else: w.delete(0, "end"); w.insert(0, v)
        for k, v in C.items(): v.set(0 if s.get(k) == "0" else 1)
        no = (s.get("no") or "").split(",")
        for k, v in NO.items(): v.set(0 if k in no else 1)
        mo.delete("1.0", "end"); mo.insert("1.0", s.get("modes") or "travail = Claude, Discord"); al.delete("1.0", "end"); al.insert("1.0", s.get("alias") or ""); sk.delete(0, "end"); sk.insert(0, s.get("skipApps") if s.get("skipSet") else "Discord")
        for k, v in M.items(): v.set(int(s.get(k) or ("0" if k == "dnd" else "1")))
        ct.delete("1.0", "end"); ct.insert("1.0", s.get("contacts") or "")
        try: pl = [c["name"] for c in json.loads(s.get("ps") or "[]")]
        except (ValueError, KeyError, TypeError): pl = []
        psl.config(text="Connectée : " + ", ".join(pl) if pl else "Pas connectée", fg=MINT if pl else DIM)
        dn.config(text=s.get("discordName") or "Pas connecté"); sn.config(text=s.get("scUser") or "Pas connecté")
    def say(t, c=AMB): note.config(text=t, fg=c)
    def send(): collect(); say("J'envoie…") if push() else say("C'est enregistré. Je l'enverrai dès que ton téléphone sera là.")
    bt = tk.Frame(r, bg=BG); bt.pack(fill="x", padx=px(24), pady=(px(10), px(6))); button(bt, "Envoyer au téléphone", send, True).pack(side="left"); button(bt, "Relier un autre téléphone", lambda: (tell({"t": "bye"}), cfg.pop("key", None), cfg.pop("ip", None), save(), link and link.close(), wake_loop.set())).pack(side="left", padx=px(10))
    ft = tk.Frame(r, bg=BG); ft.pack(pady=(px(4), px(12))); tk.Label(ft, text="fait par math_0235   ·   version %s   ·  " % NAME, font=F(9), bg=BG, fg=DIM).pack(side="left")
    tk.Button(ft, text="Chercher une mise à jour", font=F(9, "underline"), bg=BG, fg=AMB, activebackground=BG, activeforeground=INK, relief="flat", bd=0, highlightthickness=0, cursor="hand2", command=lambda: (say("Je regarde…"), threading.Thread(target=update, args=(True,), daemon=True).start())).pack(side="left")
    def countdown(what):
        w = tk.Toplevel(r); w.title("Nora"); w.configure(bg=BG); w.attributes("-topmost", True); n = [10]; verb = {"off": "s'éteint", "restart": "redémarre", "sleep": "se met en veille"}[what]
        l = tk.Label(w, font=F(14, "bold"), bg=BG, fg=INK); l.pack(padx=px(30), pady=px(16)); button(w, "Annuler", w.destroy, True).pack(pady=(0, px(16)))
        def tick():
            if not w.winfo_exists(): return
            if n[0] == 0: w.destroy(); return power(what)
            l.config(text="Ton PC %s dans %d s" % (verb, n[0])); n[0] -= 1; w.after(1000, tick)
        tick()
    def pump():
        try:
            while True:
                k, d = ev.get_nowait()
                if k == "state":
                    state.config(text={"on": "Téléphone relié", "off": "Téléphone introuvable, je réessaie", "new": "Pas encore relié"}[d], fg=MINT if d == "on" else DIM)
                    pair.pack(fill="x", padx=px(24), pady=px(6), after=note) if d == "new" else pair.pack_forget()
                elif k == "fill":
                    fill()
                    if d: say("À finir sur le téléphone : " + ", ".join(d) + ".")
                elif k == "said": wrote("nora", d)
                elif k == "mod": mst.config(text="Module installé, tout est prêt" if d[0] else "Module pas encore installé", fg=MINT if d[0] else INK)
                elif k == "cable":
                    cb.config(text=d[0], fg=RED if d[1] else AMB)
                    if qrw[0] and qrw[0].winfo_exists(): qrl[0].config(text=d[0], fg=RED if d[1] else MINT if d[0].startswith("C'est installé") else AMB)
                elif k == "miss" and flat(d) not in flat(al.get("1.0", "end")): al.insert("end", ("" if al.get("1.0", "end").strip() == "" else "\n") + d + " = "); say("Je n'ai pas reconnu « %s ». Va dans Applis et écris le vrai nom après le signe =." % d)
                elif k == "ps": psl.config(text=d[0], fg=RED if d[1] else MINT)
                elif k == "page": tab(d)
                elif k == "wish": dsName.delete(0, "end"); dsName.insert(0, d["name"]); dsTheme.delete(0, "end"); dsTheme.insert(0, d["theme"])
                elif k == "bot": dsMsg.config(text=d[0], fg=RED if d[1] else MINT)
                elif k == "boot": bl.config(text=d[0], fg=RED if d[1] else AMB)
                elif k == "note": say(d)
                elif k == "bad": say(d, RED)
                elif k == "show": r.deiconify(); r.lift()
                elif k == "restart": subprocess.Popen([sys.executable, os.path.abspath(__file__), "--again", "--updated"]); keep.close(); os._exit(0)
                elif k == "cmd":
                    c = d.get("c")
                    if c in ("open", "close", "vol", "media", "find", "site", "scene", "server", "serverok", "press", "dcall", "sys", "dm"): threading.Thread(target=lambda c=c, a=str(d.get("a", ""))[:2000], w=d.get("how", ""): (lambda t: tell({"t": "done", "text": t, "nf": bool(w) and t.startswith("Je ne trouve pas")}))(act(c, a, w)), daemon=True).start()
                    elif c == "lock": tell({"t": "done", "text": "Ton PC est verrouillé."}); power("lock")
                    elif c in ("off", "restart", "sleep"): tell({"t": "done", "text": "D'accord, dans dix secondes. Tu peux annuler sur l'écran."}); countdown(c)
        except queue.Empty: pass
        r.after(120, pump)
    fill(); tab("Parler" if cfg.get("key") else "Réglages"); pump()
    if "--updated" in sys.argv: say("Mise à jour réussie : tu es en version %s." % NAME)
    if "--quiet" in sys.argv: r.iconify()
    threading.Thread(target=loop, daemon=True).start()
    if WIN: threading.Thread(target=update, daemon=True).start()
    if WIN and not cfg["set"].get("ps"):
        try: old = consoles()
        except Exception: old = []
        if old: ps_keep(old)   # déjà associée par NOX REMOTE : rien à refaire
    r.mainloop()
if __name__ == "__main__": main()
