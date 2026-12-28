// Lit ce qu'il y a dans un QR code et dit d'où ça vient. Aucune ouverture sans ton accord.
(function (root) {
  var KNOWN = { 'snapchat.com': 'Snapchat', 'instagram.com': 'Instagram', 'ig.me': 'Instagram', 'tiktok.com': 'TikTok', 'discord.gg': 'Discord', 'discord.com': 'Discord', 'discordapp.com': 'Discord', 'youtube.com': 'YouTube', 'youtu.be': 'YouTube', 'facebook.com': 'Facebook', 'fb.me': 'Facebook', 'm.me': 'Messenger', 'wa.me': 'WhatsApp', 'whatsapp.com': 'WhatsApp', 't.me': 'Telegram', 'twitch.tv': 'Twitch', 'kick.com': 'Kick', 'spotify.com': 'Spotify', 'soundcloud.com': 'SoundCloud', 'x.com': 'X', 'twitter.com': 'X', 'linkedin.com': 'LinkedIn', 'paypal.com': 'PayPal', 'payconiq.com': 'Payconiq', 'bancontact.com': 'Bancontact', 'google.com': 'Google', 'goo.gl': 'Google', 'apple.com': 'Apple', 'microsoft.com': 'Microsoft', 'amazon.com': 'Amazon', 'amazon.com.be': 'Amazon', 'amazon.fr': 'Amazon', 'netflix.com': 'Netflix', 'steampowered.com': 'Steam', 's.team': 'Steam', 'steamcommunity.com': 'Steam', 'epicgames.com': 'Epic Games', 'playstation.com': 'PlayStation', 'github.com': 'GitHub', 'linktr.ee': 'Linktree', 'bpost.be': 'bpost', 'itsme.be': 'itsme', 'belgium.be': "l'État belge", 'wikipedia.org': 'Wikipédia', 'mcdonalds.com': "McDonald's", 'menulog.com': 'Menulog', 'eventbrite.com': 'Eventbrite', 'roblox.com': 'Roblox', 'vinted.be': 'Vinted' };
  var SHORT = { 'bit.ly': 1, 'tinyurl.com': 1, 't.co': 1, 'is.gd': 1, 'cutt.ly': 1, 'ow.ly': 1, 'rb.gy': 1, 'shorturl.at': 1, 'tiny.cc': 1, 'qr.link': 1, 'buff.ly': 1, 'rebrand.ly': 1, 'urlz.fr': 1, 'qrco.de': 1, 'q-r.to': 1, 'qr.ae': 1, 'l.ead.me': 1, 'me-qr.com': 1 };
  var BRANDS = ['snapchat', 'instagram', 'tiktok', 'discord', 'paypal', 'payconiq', 'bancontact', 'netflix', 'amazon', 'google', 'facebook', 'microsoft', 'apple', 'steam', 'bpost', 'itsme', 'belfius', 'kbc', 'bnpparibas', 'roblox', 'epicgames', 'playstation', 'whatsapp', 'vinted'];
  function base(h) { var p = h.split('.'); if (p.length < 3) return h; var l2 = p.slice(-2).join('.'); return /^(com|co|org|net|gov|ac)\.[a-z]{2}$/.test(l2) ? p.slice(-3).join('.') : l2; }
  function dec(s) { try { return decodeURIComponent(s.replace(/\+/g, ' ')); } catch (e) { return s; } }
  function lev(a, b) { var d = [], i, j; for (i = 0; i <= a.length; i++) { d[i] = [i]; for (j = 1; j <= b.length; j++) d[i][j] = i ? Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] !== b[j - 1])) : j; } return d[a.length][b.length]; }
  function url(t) {
    var u; try { u = new URL(t); } catch (e) { return null; } if (!/^https?:$/.test(u.protocol)) return null;
    var h = u.hostname.toLowerCase().replace(/^www\./, ''), b = base(h), who = KNOWN[h] || KNOWN[b], path = dec(u.pathname).replace(/\/+$/, ''), seg = path.split('/').filter(Boolean), r = { kind: 'site', from: who || h, host: h, url: u.href, title: who ? 'Une page ' + who : 'Un site internet', info: h + (path.length > 1 ? path : ''), warn: '', act: 'Ouvrir' };
    var core = b.split('.')[0].replace(/0/g, 'o').replace(/1/g, 'l').replace(/3/g, 'e').replace(/5/g, 's').replace(/-/g, '');
    // connexion par QR code : le piège classique pour voler un compte
    if (b === 'discord.com' && seg[0] === 'ra' || b === 's.team' && seg[0] === 'q' || /(^|\.)accounts\.google\.com$|(^|\.)login\./.test(h) && /qr|device/i.test(u.href)) { r.kind = 'login'; r.title = 'Une connexion à un compte ' + (who || ''); r.warn = "Attention : ce QR code connecte quelqu'un à ton compte " + (who || '') + '. Ne le valide jamais, sauf si c\'est toi qui te connectes sur ton propre écran.'; r.act = ''; return r; }
    if (u.username || u.password) r.warn = 'Ce lien est fait pour tromper : le vrai site est ' + h + '.';
    else if (/^\d+(\.\d+){3}$|^\[/.test(h)) r.warn = "Ce lien va vers une adresse sans nom. C'est louche.";
    else if (/(^|\.)xn--/.test(h)) r.warn = 'Le nom du site contient des lettres déguisées. Méfie-toi.';
    else if (!who && !SHORT[b]) { var fake = BRANDS.filter(function (x) { return core !== x ? (core.indexOf(x) >= 0 && x.length > 4) || (x.length > 5 && lev(core, x) === 1) || h.split('.').slice(0, -2).indexOf(x) >= 0 : b.split('.')[0] !== x; })[0]; if (fake) r.warn = 'Ce site ressemble à ' + fake + ', mais ce n\'est peut-être pas le vrai. Ne mets aucun mot de passe.'; }
    if (/\.(apk|exe|msi|bat|scr|zip|rar)$/i.test(path)) r.warn = 'Ce lien télécharge un fichier (' + path.split('.').pop().toUpperCase() + "). Ne l'ouvre pas si tu ne sais pas d'où il vient.";
    if (!r.warn && u.protocol === 'http:' && !who) r.warn = "Ce site n'est pas sécurisé. N'y écris rien de privé.";
    if (SHORT[b]) { r.kind = 'short'; r.title = 'Un lien raccourci'; r.from = b; r.info = 'Il cache la vraie adresse. Je regarde où il mène…'; return r; }
    var user = '';
    if (b === 'snapchat.com') { user = seg[0] === 'add' ? seg[1] : /^@/.test(seg[0] || '') ? seg[0].slice(1) : u.searchParams.get('username') || ''; if (/^[\w.-]{3,30}$/.test(user || '')) { r.kind = 'snap'; r.user = user; r.title = 'Le Snap de ' + user; r.info = 'Une personne à ajouter sur Snapchat'; r.act = 'Ajouter sur Snap'; r.url = 'https://www.snapchat.com/add/' + encodeURIComponent(user); } }
    else if (b === 'instagram.com' && seg[0] && !/^(p|reel|reels|stories|explore|accounts|tv)$/.test(seg[0])) { r.title = "L'Instagram de " + seg[0]; r.info = 'Un profil Instagram'; r.act = 'Voir le profil'; }
    else if (b === 'tiktok.com' && /^@/.test(seg[0] || '')) { r.title = (seg[1] === 'video' ? 'Une vidéo TikTok de ' : 'Le TikTok de ') + seg[0].slice(1); r.info = 'TikTok'; r.act = 'Voir'; }
    else if (b === 'discord.gg' || b === 'discord.com' && seg[0] === 'invite') { r.title = 'Une invitation à un serveur Discord'; r.info = 'Code : ' + seg[seg.length - 1]; r.act = "Voir l'invitation"; }
    else if (b === 'wa.me') { r.title = 'Une discussion WhatsApp'; r.info = seg[0] ? 'Numéro : +' + seg[0] : ''; }
    else if (b === 'youtube.com' || b === 'youtu.be') { r.title = 'Une vidéo ou une chaîne YouTube'; }
    else if (/^(payconiq|bancontact|paypal)\./.test(b)) { r.kind = 'pay'; r.title = 'Un paiement ' + who; r.warn = 'Vérifie bien le nom et le montant avant de payer. Je ne paie jamais à ta place.'; }
    return r;
  }
  function fields(t) { var o = {}, re = /([A-Z]+):((?:\\.|[^;\\])*);/g, m; while ((m = re.exec(t))) o[m[1]] = m[2].replace(/\\(.)/g, '$1'); return o; }
  function read(t) {
    t = String(t || '').trim(); var m, f, u;
    if (/^wifi:/i.test(t)) { f = fields(t.slice(5) + ';'); if (f.T === 'ADB') return { kind: 'text', title: 'Un code pour installer les modules de Nora', from: 'Nora sur ton PC', info: 'Vise-le depuis « Débogage sans fil » du téléphone, pas ici.', warn: '', act: '' }; return { kind: 'wifi', title: 'Le wifi « ' + (f.S || '') + ' »', from: 'une box ou un routeur', info: f.P ? 'Mot de passe : ' + f.P : 'Sans mot de passe', warn: f.P ? '' : "Ce wifi est ouvert : évite d'y aller sur ta banque.", act: f.P ? 'Me connecter' : 'Ouvrir le wifi', copy: f.P || '', hide: true }; }
    if (/^otpauth(-migration)?:/i.test(t)) return { kind: 'secret', title: 'Une clé de double authentification', from: dec((/issuer=([^&]+)/.exec(t) || [])[1] || 'un compte à toi'), info: 'À ouvrir seulement avec ton appli de codes.', warn: "C'est un secret : ne montre ce QR code à personne.", act: '' };
    if ((m = /^(?:tel):(.+)$/i.exec(t))) return { kind: 'tel', title: 'Un numéro de téléphone', from: 'le ' + dec(m[1]), info: dec(m[1]), warn: /^(\+?32|0)?(90|70)\d/.test(m[1].replace(/\D/g, '').replace(/^32/, '0').replace(/^0/, '')) ? 'Ce numéro est peut-être payant.' : '', act: 'Appeler', num: m[1] };
    if ((m = /^sms(?:to)?:([^:?]*)(?::|\?body=)?(.*)$/i.exec(t))) return { kind: 'sms', title: 'Un SMS déjà écrit', from: 'pour le ' + m[1], info: dec(m[2]), warn: m[1].replace(/\D/g, '').length < 6 ? 'Un numéro court peut être payant.' : '', act: 'Préparer le SMS', num: m[1], body: dec(m[2]) };
    if (/^(mailto:|matmsg:)/i.test(t)) { m = /^mailto:([^?]+)/i.exec(t) || /TO:([^;]+)/i.exec(t) || ['', '']; return { kind: 'mail', title: 'Un e-mail à écrire', from: m[1], info: m[1], warn: '', act: 'Écrire', url: 'mailto:' + m[1] }; }
    if (/^begin:vcard/i.test(t)) { var fn = (/^FN[^:]*:(.+)$/mi.exec(t) || /^N[^:]*:(.+)$/mi.exec(t) || [])[1] || '', te = (/^TEL[^:]*:(.+)$/mi.exec(t) || [])[1] || ''; return { kind: 'card', title: 'La carte de visite de ' + fn.replace(/;/g, ' ').trim(), from: ((/^ORG[^:]*:(.+)$/mi.exec(t) || [])[1] || 'une personne').replace(/;+$/, ''), info: te, warn: '', act: te ? 'Appeler' : '', num: te }; }
    if (/^mecard:/i.test(t)) { f = fields(t.slice(7)); return { kind: 'card', title: 'La carte de visite de ' + (f.N || '').replace(',', ' '), from: 'une personne', info: f.TEL || '', warn: '', act: f.TEL ? 'Appeler' : '', num: f.TEL }; }
    if ((m = /^geo:(-?[\d.]+),(-?[\d.]+)/i.exec(t))) return { kind: 'geo', title: 'Un endroit sur la carte', from: 'une position GPS', info: m[1] + ', ' + m[2], warn: '', act: 'Voir sur la carte', url: 'https://www.google.com/maps/search/?api=1&query=' + m[1] + ',' + m[2] };
    if (/^BCD\r?\n/.test(t)) { f = t.split(/\r?\n/); return { kind: 'pay', title: 'Un virement bancaire', from: f[5] || 'inconnu', info: (f[7] || '').replace(/^EUR/, '') + ' € pour ' + (f[5] || '?'), warn: 'À ouvrir seulement avec ton appli de banque. Vérifie le nom et le montant.', act: '' }; }
    if (/^(bitcoin|ethereum|litecoin|solana):/i.test(t)) return { kind: 'pay', title: 'Un paiement en cryptomonnaie', from: t.split(':')[0], info: 'Un paiement comme ça ne peut pas être annulé.', warn: "C'est très utilisé par les arnaqueurs.", act: '' };
    if (/^(1|2)@[\w+/=,-]{40,}/.test(t)) return { kind: 'login', title: 'Une connexion à WhatsApp Web', from: 'WhatsApp', info: '', warn: "Attention : ce QR code donne accès à tes messages WhatsApp. Ne le valide que si c'est ton propre ordinateur.", act: '' };
    if ((u = url(t) || (/^(www\.)?[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}(\/\S*)?$/i.test(t) ? url('https://' + t) : null))) return u;
    if (/^\d{8,14}$/.test(t)) return { kind: 'text', title: 'Un numéro de produit', from: "l'emballage d'un article", info: t, warn: '', act: 'Chercher sur Google', url: 'https://www.google.com/search?q=' + t };
    if ((m = /^([a-z][a-z0-9+.-]{1,20}):/i.exec(t)) && !/\s/.test(t.slice(0, 30))) return { kind: 'app', title: 'Un lien pour une appli', from: m[1], info: t.slice(0, 120), warn: "Je ne connais pas cette appli, je ne l'ouvre pas.", act: '' };
    return { kind: 'text', title: 'Un simple texte', from: 'personne en particulier', info: t.slice(0, 600), warn: '', act: 'Copier', copy: t.slice(0, 2000) };
  }
  root.Scan = { read: read, SHORT: SHORT };
})(typeof window === 'undefined' ? module.exports : window);
// ---------- l'écran du lecteur ----------
if (typeof document !== 'undefined') (function () {
  var box, vid, cvx, ctx, stream = null, timer = 0, now = null, lamp = false, by = '', quiet = 0;
  function el2(t, c, x) { var e = document.createElement(t); e.className = c || ''; if (x) e.textContent = x; return e; }
  function build() {
    box = $('scan'); box.textContent = ''; vid = el2('video'); vid.muted = true; vid.setAttribute('playsinline', ''); cvx = document.createElement('canvas'); ctx = cvx.getContext('2d', { willReadFrequently: true });
    var top = el2('div', 'stop'), x = el2('button', 'sx', 'Fermer'), l = el2('button', 'sx', 'Lampe'), pic = el2('label', 'sx', 'Photo'), inp = el2('input'); inp.type = 'file'; inp.accept = 'image/*'; inp.hidden = true; pic.append(inp); x.onclick = close; l.id = 'slamp'; l.onclick = light; inp.onchange = function () { photo(inp.files[0]); inp.value = ''; };
    top.append(x, pic, l); var f = el2('div', 'sframe'); f.id = 'sframe'; var c = el2('div', 'scard'); c.id = 'scard'; box.append(vid, f, top, c); hint();
  }
  function hint(t) { var c = $('scard'); c.className = 'scard'; c.textContent = ''; c.append(el2('p', 'st', t || 'Vise un QR code')); var y = el2('button', 'sl', 'C\'est un code Snap jaune ?'); y.onclick = function () { close(); say("Seul Snapchat sait lire ses codes jaunes. Je te l'ouvre : reste appuyé sur le code pour ajouter la personne.", function () { N.openApp('com.snapchat.android'); idle(); }); }; c.append(y); $('sframe').className = 'sframe'; }
  function start() {
    if (!navigator.mediaDevices) return hint("La caméra n'est pas disponible ici. Touche Photo.");
    navigator.mediaDevices.getUserMedia({ video: { facingMode: { ideal: 'environment' }, width: { ideal: 1280 }, height: { ideal: 720 } }, audio: false }).then(function (s) { if (!open_()) return s.getTracks().forEach(function (t) { t.stop(); }); stream = s; vid.srcObject = s; vid.play(); clearInterval(timer); timer = setInterval(look2, 140); }).catch(function () { hint('Je ne peux pas ouvrir la caméra. Touche Photo pour choisir une image.'); });
  }
  function open_() { return box && box.classList.contains('on'); }
  function look2() { if (now || !vid.videoWidth) return; var k = Math.min(1, 720 / Math.max(vid.videoWidth, vid.videoHeight)); find(vid, vid.videoWidth * k | 0, vid.videoHeight * k | 0); }
  function find(src, w, h) { cvx.width = w; cvx.height = h; ctx.drawImage(src, 0, 0, w, h); var r = jsQR(ctx.getImageData(0, 0, w, h).data, w, h, { inversionAttempts: ++quiet % 3 ? 'dontInvert' : 'attemptBoth' }); if (r && r.data) { got(r.data); return true; } return false; }
  function photo(f) { if (!f) return; var i = new Image(), u = URL.createObjectURL(f); i.onload = function () { var ok = [1000, 1600, 600].some(function (m) { var k = Math.min(1, m / Math.max(i.width, i.height)); quiet = 2; return find(i, i.width * k | 0, i.height * k | 0); }); URL.revokeObjectURL(u); if (!ok) { now = null; hint('Je ne trouve pas de QR code dans cette photo.'); } }; i.src = u; }
  function got(t) { now = Scan.read(t); N.buzz(); $('sframe').className = 'sframe ok'; show2(); if (now.kind === 'short') { by = now.from; N.unshort(now.url); return; } tellIt(); }
  function show2() {
    var c = $('scard'), r = now; c.className = 'scard big' + (r.warn ? ' bad' : ''); c.textContent = '';
    c.append(el2('h2', '', r.title), el2('p', 'sf', "D'où ça vient : " + r.from), el2('p', 'si', r.info || '')); if (by && r.kind !== 'short') c.append(el2('p', 'sf', 'Caché derrière un lien raccourci ' + by)); if (r.warn) c.append(el2('p', 'sw', r.warn));
    var a = el2('div', 'sacts'), n = el2('button', 'sx', 'Un autre'); n.onclick = again2; if (r.act) { var b = el2('button', 'go', r.act); b.onclick = function () { act2(r); }; a.append(b); } a.append(n); c.append(a);
  }
  function tellIt() {
    var r = now, t = r.title + '. ' + (r.kind === 'site' && r.title.indexOf(r.from) < 0 ? 'Ça vient de ' + r.from.replace(/\./g, ' point ') + '. ' : r.kind === 'text' ? r.info.slice(0, 160) + '. ' : '') + (r.warn || ''); // le mot de passe du wifi n'est jamais dit à voix haute
    if (!r.act || r.warn) return say(t, function () { idle(); }); 
    question(t + ' ' + (r.kind === 'snap' ? "Je l'ajoute ?" : r.kind === 'tel' || r.kind === 'card' ? "J'appelle ?" : r.kind === 'text' ? 'Je le copie ?' : "Je l'ouvre ?"), function (a) { if (now === r && B.yes(a)) act2(r); else say("D'accord."); });
  }
  function act2(r) {
    if (r.copy) N.copy(r.copy, !!r.hide);
    if (r.kind === 'text' && r.copy) return say('C\'est copié.');
    close();
    if (r.kind === 'snap') { if (!N.view(r.url, 'com.snapchat.android')) return say("Je n'arrive pas à ouvrir Snapchat."); return N.handsOk() ? N.hands('addsnap', r.user) : say('Voilà son profil. Touche Ajouter.'); }
    if (r.kind === 'wifi') return say(r.copy ? 'Le mot de passe est copié. Choisis le wifi et colle-le.' : 'Choisis le wifi dans la liste.', function () { N.settings('wifi'); idle(); });
    if (r.kind === 'tel' || r.kind === 'card') { N.dial(r.num); return idle(); }
    if (r.kind === 'sms') { N.sms(r.num, r.body); return idle(); }
    if (!/^(https?|mailto):/i.test(r.url || '') || !N.view(r.url, '')) return say("Je n'arrive pas à l'ouvrir."); idle();
  }
  function again2() { now = null; by = ''; token++; N.hush(); hint(); idle(); }
  function light() { var t = stream && stream.getVideoTracks()[0]; if (!t) return; lamp = !lamp; t.applyConstraints({ advanced: [{ torch: lamp }] }).catch(function () { hint("La lampe ne marche pas avec cette caméra."); }); }
  function close() { clearInterval(timer); lamp = false; if (stream) stream.getTracks().forEach(function (t) { t.stop(); }); stream = null; if (vid) vid.srcObject = null; now = null; by = ''; if (box) box.classList.remove('on'); }
  window.scanOpen = function () { if (!front) return say('Ouvre Nora pour que je puisse voir le QR code.'); if (open_()) return again2(); build(); box.classList.add('on'); if (N.camOk()) start(); else N.askCam(); say('Montre-moi le QR code.'); };
  window.scanCam = function (ok) { if (open_()) ok ? start() : hint("Il me faut la caméra. Touche Photo, ou autorise-la dans les réglages du téléphone."); };
  window.scanLong = function (u) { if (!now || now.kind !== 'short') return; if (u && !Scan.SHORT[u.replace(/^https?:\/\/(www\.)?/, '').split('/')[0]]) now = Scan.read(u); else { now.info = "Je n'ai pas réussi à voir où il mène."; now.warn = "Je ne sais pas où mène ce lien. Méfie-toi."; now.kind = 'site'; } show2(); tellIt(); };
  window.scanClose = function () { if (open_()) { close(); token++; N.hush(); idle(); return true; } return false; };
})();
