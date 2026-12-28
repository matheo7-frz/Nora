"""Essai sur un vrai Windows : Nora trouve un bouton d'une fenêtre et clique dessus."""
import ctypes, importlib.machinery, importlib.util, os, subprocess, sys, time, tempfile
l = importlib.machinery.SourceFileLoader('n', 'pc/Nora.pyw'); n = importlib.util.module_from_spec(importlib.util.spec_from_loader('n', l)); l.exec_module(n)
ps = '''Add-Type -AssemblyName System.Windows.Forms; $f=New-Object Windows.Forms.Form; $f.Text='Essai Nora'; $f.TopMost=$true; $y=10
foreach($t in 'J''aime','Suivre Tiziano','Suivant','Se déconnecter','Payer 12'){$b=New-Object Windows.Forms.Button; $b.Text=$t; $b.Top=$y; $b.Left=20; $b.Width=160; $y+=40; $b.Add_Click({Add-Content -Encoding utf8 $env:OUT $this.Text}); $f.Controls.Add($b)}
$tb=New-Object Windows.Forms.TextBox; $tb.Top=$y; $tb.Left=20; $tb.Width=240; $tb.Add_TextChanged({Set-Content -Encoding utf8 $env:OUT2 $this.Text}); $f.Controls.Add($tb); $f.Height=360; $f.ActiveControl=$tb
[void]$f.ShowDialog()'''
out = os.path.join(tempfile.gettempdir(), 'clics.txt'); sc = os.path.join(tempfile.gettempdir(), 'f.ps1'); open(sc, 'w', encoding='utf-8-sig').write(ps); open(out, 'w').close()
p = subprocess.Popen(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', sc], env=dict(os.environ, OUT=out, OUT2=out + '2')); u = ctypes.windll.user32
u.FindWindowW.restype = ctypes.c_void_p; w = None
for _ in range(60):
    w = u.FindWindowW(None, 'Essai Nora')
    if w: break
    time.sleep(.5)
time.sleep(2); n.key(0x86); u.SetForegroundWindow(ctypes.c_void_p(w)); time.sleep(1); u.GetForegroundWindow.restype = ctypes.c_void_p
print('fenêtre', w, 'devant', u.GetForegroundWindow() == w)
S = lambda k, v='': n.sysdo('{"k":"%s","v":"%s"}' % (k, v))
print(S('type', 'Été à Couvin 🎉 ça marche')); time.sleep(.6); typed = open(out + '2', encoding='utf-8-sig').read().strip(); print('tapé :', typed)
r = [n.press('{"q":"suivant"}'), n.tap(w, n.hang_rate, 'rien'), n.press('{"q":"payer"}'), n.press('{"q":"zzz"}')]; time.sleep(1)
c = open(out, encoding='utf-8-sig').read().split('\n'); print(r); print('clics reçus :', c); print('Discord absent :', n.discord_window(), '|', n.dcall('hang')); print('protection dpapi :', n.dpapi(n.dpapi(b'abc', True), False) == b'abc'); p.kill()
assert 'Suivant' in c and 'Se déconnecter' in c and not any('Payer' in x for x in c), 'raté'
assert typed == 'Été à Couvin 🎉 ça marche', 'texte'
q = os.path.join(tempfile.gettempdir(), 'vieux_nora.tmp'); open(q, 'w').write('x'); os.utime(q, (1e9, 1e9)); neuf = os.path.join(tempfile.gettempdir(), 'neuf_nora.tmp'); open(neuf, 'w').write('x')
for k, v in (('disk', ''), ('uptime', ''), ('state', ''), ('battery', ''), ('dark', ''), ('light', ''), ('volume', '30'), ('temp', ''), ('bin', ''), ('offin', '60'), ('offcancel', ''), ('offcancel', '')): print(k, '->', S(k, v))
print('fichier récent gardé :', os.path.exists(neuf)); assert os.path.exists(neuf)
assert n.dm_ok('@Tiziano - Discord', 'tiziano') and n.dm_ok('(2) Discord | @Tiziano', 'Tiziano') and not n.dm_ok('#general | Tiziano Fans - Discord', 'Tiziano') and not n.dm_ok('Amis - Discord', 'Tiziano') and not n.dm_ok('@Bob - Discord', 'Tiziano')
g = n.games(); print('applis :', len(g[0]), 'exe :', len(g[2]), sorted(v[0] for v in g[0].values())[:8], flush=True); [print('ouvre', x, '->', n.act('open', x), flush=True) for x in ('bloc-notes', 'bloc note', 'la calculatrice', 'Paint', 'les paramètres', 'Chrome', 'zigouigoui')]; time.sleep(3); print('vide ->', S('newnote')); print('ouverts :', [x for x in ('notepad', 'mspaint', 'chrome') if x in subprocess.run(['tasklist'], capture_output=True, text=True).stdout.lower()])
print(n.dm('{"to":"Bob","text":"x"}')); n.cfg['fails'] = []; n.got_test = n.failed('tél', 'ouvre truc', 'Je ne trouve pas truc', 1798465458606); print('raté noté :', n.cfg['fails']); assert len(n.cfg['fails']) == 1; print('TOUT BON')
