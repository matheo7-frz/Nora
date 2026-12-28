// Comprend ce que l'utilisateur demande. Aucune dépendance au téléphone : testable partout.
(function (root) {
  // même longueur que l'original, pour pouvoir y reprendre les noms tels quels
  function flat(s) { return Array.from(s).map(function (c) { if (c === '’' || c === "'" || c === '-') return ' '; var n = c.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); return n.length === c.length ? n : c.toLowerCase(); }).join(''); }
  function clean(s) { return (s || '').replace(/\s+/g, ' ').replace(/^[\s,.!?:;]+|[\s,.!?:;]+$/g, ''); }
  var WAKE = /(?:^|\s)(?:(?:dis|di|dit|dix|ok|hey|he|salut|bonjour|coucou|eh)\s+)?(dinora|dinorah|nora|norah|noura|naura|n aura)(?=$|[\s,.!?])/;
  var WAKE0 = /^(laura|aura|mora|flora)(?=$|[\s,.!?])/;
  function wake(alts) {
    var hit = null;
    (alts || []).forEach(function (a) {
      var f = flat(a), m = WAKE.exec(f) || WAKE0.exec(f); if (!m) return;
      var rest = clean(a.slice(m.index + m[0].length)); if (!rest) { var b = clean(a.slice(0, m.index)); if (b.split(' ').length > 2) rest = b; }
      if (hit === null) hit = rest;
    });
    return hit;
  }
  var NUM = { un: 1, une: 1, deux: 2, trois: 3, quatre: 4, cinq: 5, six: 6, sept: 7, huit: 8, neuf: 9, dix: 10, onze: 11, douze: 12, treize: 13, quatorze: 14, quinze: 15, seize: 16, vingt: 20, trente: 30, quarante: 40, cinquante: 50, soixante: 60, septante: 70, nonante: 90, cent: 100, demi: .5, midi: 12, minuit: 0 };
  function num(x) { if (x == null) return NaN; x = String(x).trim().replace(',', '.'); return x in NUM ? NUM[x] : parseFloat(x); }
  var N = '(\\d+(?:[.,]\\d+)?|' + Object.keys(NUM).join('|') + ')';
  function duration(f) {
    var s = 0, ok = false, re = new RegExp('(?:^|\\s)' + N + '\\s*(heures?|h|minutes?|min|secondes?|sec|s)(?=$|[\\s,.])(\\s+et\\s+demie?)?', 'g'), m;
    if (/demi heure/.test(f)) return 1800; if (/quart d heure/.test(f)) return 900;
    while ((m = re.exec(f))) { var u = m[2][0] === 'h' ? 3600 : m[2][0] === 'm' ? 60 : 1; s += num(m[1]) * u + (m[3] ? u / 2 : 0); ok = true; }
    return ok ? Math.round(s) : 0;
  }
  var U = { zero: 0, un: 1, une: 1, deux: 2, trois: 3, quatre: 4, cinq: 5, six: 6, sept: 7, huit: 8, neuf: 9, dix: 10, onze: 11, douze: 12, treize: 13, quatorze: 14, quinze: 15, seize: 16 }, T = { vingt: 20, vingts: 20, trente: 30, quarante: 40, cinquante: 50, soixante: 60, septante: 70, huitante: 80, nonante: 90 };
  // "trente cinq" -> 35 : l'écoute hors ligne écrit les nombres en lettres
  function digits(s) {
    if (/\d/.test(s)) return s; var w = s.split(/\s+/), out = [], i = 0;
    while (i < w.length) {
      var v = 0, k = i, cnt = 0, f;
      while (k < w.length) { f = flat(w[k]).replace(/ /g, ''); if (f === 'et' && cnt && k + 1 < w.length && (flat(w[k + 1]) in U)) { k++; continue; } if (f in T) { if (T[f] === 20 && v % 100 === 4) v += 76; else if (v % 100 === 0) v += T[f]; else break; } else if (f in U) { if (v % 100 !== 0 && (v % 10 !== 0 || v % 100 < 20) || (v % 10 === 0 && v % 100 === 0 && cnt && v < 100)) break; v += U[f]; } else if (f === 'cent' || f === 'cents') { v = (v || 1) * 100; } else break; cnt++; k++; }
      if (cnt > 1) { out.push(String(v)); i = k; } else { out.push(w[i]); i++; }
    }
    return out.join(' ');
  }
  function understand(raw) {
    raw = digits(raw || ''); var t = clean(raw), f = flat(t), m;
    m = /^(?:(?:est ce que|dis(?!\s+(?:a|moi)\s)|bon|alors|euh|stp|s il te plait)[\s,]+)*(?:(?:tu peux|peux tu|tu veux bien|je veux que tu|je voudrais que tu|il faut que tu|vas y)\s+)?(?:(?:me|nous|m|dis\s+moi)\s+(?=mettre|dire|lire|donner|lancer|jouer))?/.exec(f);
    if (m && m[0].length < t.length) { t = t.slice(m[0].length); f = f.slice(m[0].length); }
    m = /[\s,]+(?:s il te plait|stp|merci)$/.exec(f); if (m) { t = t.slice(0, m.index); f = f.slice(0, m.index); }
    f = f.replace(/^mettre /, 'mets   ').replace(/^lancer /, 'lance  ').replace(/^jouer /, 'joue  ').replace(/^allumer /, 'allume  ').replace(/^eteindre /, 'eteins   ').replace(/^repondre /, 'reponds  ').replace(/^ouvrir /, 'ouvre  ').replace(/^lire /, 'lis  ').replace(/^ajouter /, 'ajoute  ');
    function has(r) { m = r.exec(f); return !!m; }
    var onTel = /\s+(?:sur|depuis|dans)\s+(?:mon\s+|le\s+)?(?:telephone|tel|portable|gsm)$/.exec(f), tel = !!onTel; if (tel) { t = t.slice(0, onTel.index); f = f.slice(0, onTel.index); }
    // reprend le texte d'origine du groupe final de m
    function tail(g) { var i = f.length - m[g].length; return clean(t.slice(i)); }

    // « ouvre-moi », « mets-nous » : on enlève le petit mot
    m = /^((?:ouvre|lance|mets|allume|cherche|demarre|ferme|trouve|affiche)\s+)(?:moi|nous)\s+/.exec(f); if (m) { t = t.slice(0, m[1].length) + t.slice(m[0].length); f = f.slice(0, m[1].length) + f.slice(m[0].length); }
    // appels Discord sur le PC : « coupe l'appel Discord sur mon PC », « coupe mon micro »
    var AZ = '(?:\\s+(?:de|du|d|sur|dans)?\\s*(?:mon\\s+|le\\s+|l\\s+)?(?:discord|pc|p c|ordi|ordinateur))*$', CA = '(?:l |mon |le |cet |un )?(?:appel|appelle|vocal|salon vocal|communication|conversation vocale)';
    if (new RegExp('^(?:coupe|couper|raccroche|raccrocher|quitte|quitter|termine|terminer|arrete|arreter|ferme|fermer|stoppe|deconnecte|deconnecte moi|mets fin a)\\s+(?:de\\s+|du\\s+|a\\s+)?' + CA + AZ).test(f) || new RegExp('^(?:raccroche|raccrocher)' + AZ).test(f)) return { do: 'pccmd', c: 'dcall', a: 'hang' };
    if (new RegExp('^(?:coupe|couper|mute|muter|desactive|remets|remettre|reactive|active|rallume|allume|ouvre)\\s+(?:mon |le )?(?:micro|microphone)' + AZ).test(f)) return { do: 'pccmd', c: 'dcall', a: 'mute' };
    if (new RegExp('^(?:mets moi en sourdine|coupe (?:mon |le )casque|mets (?:mon |le )casque en sourdine|sourdine)' + AZ).test(f)) return { do: 'pccmd', c: 'dcall', a: 'deaf' };
    if (new RegExp('^(?:(?:decroche|decrocher)(?:\\s+' + CA + ')?|(?:accepte|accepter|prends|prendre|reponds a|repondre a)\\s+' + CA + ')' + AZ).test(f)) return { do: 'pccmd', c: 'dcall', a: 'take' };
    if (new RegExp('^(?:refuse|refuser|rejette|ignore)\\s+' + CA + AZ).test(f)) return { do: 'pccmd', c: 'dcall', a: 'deny' };
    // les mains : « appuie sur Envoyer », « descends », « reviens en arrière »
    var hp = /\s+(?:sur|depuis|dans)\s+(?:mon\s+|le\s+|l\s+)?(?:pc|p c|ordi|ordinateur)$/.exec(f), hf = hp ? f.slice(0, hp.index) : f, ht = hp ? t.slice(0, hp.index) : t, hpc = !!hp;
    // la grosse liste du PC : [phrase, commande, demande « sur mon PC » ?]
    var W = '(?:\\s+(?:du|de|sur|dans)\\s+(?:mon\\s+|le\\s+|l\\s+)?(?:pc|p c|ordi|ordinateur|bureau))?$', X = function (r) { return new RegExp('^(?:' + r + ')' + W).test(hf); }, S = function (k, v) { return { do: 'pccmd', c: 'sys', a: JSON.stringify({ k: k, v: v || '' }), k: k }; };
    var PCL = [['(?:vide|vider|nettoie|efface) (?:la |ma )?(?:corbeille|poubelle)', 'bin'], ['(?:supprime|vide|nettoie|efface) (?:les |mes )?(?:fichiers )?temporaires|(?:nettoie|fais le menage (?:sur|dans)) (?:mon |le |l )?(?:pc|ordi|ordinateur)', 'temp'],
      ['(?:ouvre |fais )?(?:un )?nouvel onglet|ouvre un onglet', 'tabnew'], ['ferme (?:l |cet |mon )?onglet', 'tabclose'], ['(?:rouvre|remets) (?:l |le dernier |mon )?onglet(?: ferme)?', 'tabback'], ['onglet suivant|change d onglet|passe a l onglet suivant', 'tabnext'], ['onglet precedent', 'tabprev'],
      ['(?:actualise|rafraichis|recharge)(?: la page)?', 'reload'], ['ferme (?:la |cette |ma )?fenetre', 'winclose'], ['(?:reduis|minimise) (?:la |cette )?fenetre', 'winmin'], ['agrandis (?:la |cette )?fenetre|(?:mets )?la fenetre en grand', 'winmax'], ['(?:mets |met )?(?:la |cette )?fenetre a gauche', 'winleft'], ['(?:mets |met )?(?:la |cette )?fenetre a droite', 'winright'], ['change de fenetre|fenetre suivante|autre fenetre', 'winnext'], ['(?:reduis|minimise|cache) (?:tout|toutes les fenetres)|(?:montre|affiche)(?: moi)? (?:le |mon )?bureau', 'desktop'], ['(?:mets (?:en )?|passe en )?plein ecran|enleve le plein ecran', 'full'],
      ['(?:ouvre |affiche )?(?:le )?gestionnaire (?:des|de) taches', 'taskmgr'], ['ouvre (?:l )?explorateur(?: de fichiers)?|ouvre mes fichiers', 'explorer'], ['clippe(?: ca| moi ca)?|clip ca|(?:fais|enregistre) (?:un|le) clip|enregistre les (?:dernieres|trente|30) (?:trente |30 )?secondes', 'clip'], ['(?:enregistre|filme) (?:l |mon )?ecran|(?:lance|arrete|stoppe) l enregistrement(?: de l ecran)?', 'record'],
      ['(?:mets |passe |active )?(?:le |en )?(?:mode |theme )sombre', 'dark'], ['(?:mets |passe |active )?(?:le |en )?(?:mode |theme )clair', 'light'], ['(?:annule|arrete) (?:l )?(?:extinction|arret)(?: programmee?)?', 'offcancel'], ['(?:etends|etendre) (?:l |les )?ecrans?', 'extend'], ['(?:duplique|dupliquer) (?:l |les )?ecrans?', 'clone'],
      ['(?:combien (?:il )?(?:me )?reste (?:t il )?(?:de|d) (?:place|espace)(?: disque)?|combien de place (?:il )?(?:me )?reste|(?:l )?espace disque)', 'disk'], ['(?:mon |le )?(?:pc|ordi) est allume depuis (?:combien de temps|quand)|depuis quand (?:mon |le )?(?:pc|ordi) est allume', 'uptime']];
    for (var pi = 0; pi < PCL.length; pi++) if (X(PCL[pi][0]) && !(tel && !hpc)) return S(PCL[pi][1]);
    var fo = /^(?:ouvre|montre|affiche|va dans)\s+(?:moi\s+)?(?:le\s+|la\s+|les\s+|mes\s+|mon\s+|l\s+)?(?:dossier\s+)?(?:des\s+|de\s+|mes\s+)?(telechargements?|documents?|images?|videos|musiques|bureau|corbeille|captures(?: d ecran)?)$/.exec(hf);
    if (fo && (hpc || /dossier|telechargement|corbeille/.test(hf))) return S('folder', fo[1].split(' ')[0].replace(/s$/, ''));
    if (/^(?:donne moi |dis moi )?(?:l etat|la memoire|la ram) (?:de |du )(?:mon |le )?(?:pc|ordi|ordinateur)$|^comment va mon (?:pc|ordi)$/.test(f)) return S('state');
    var ti = /^eteins\s+(?:mon |le |l )?(?:pc|p c|ordi|ordinateur)\s+dans\s+(.+)$/.exec(f), tn = ti && new RegExp('^' + N + '\\s*(min|minutes?|h|heures?)(?:\\s+et\\s+demie)?$').exec(ti[1]);
    if (tn) return S('offin', String(Math.max(1, Math.min(1440, Math.round(num(tn[1]) * (/^h/.test(tn[2]) ? 60 : 1) + (/demie/.test(ti[1]) ? 30 : 0))))));
    if (hpc) {
      var HP = [['copie|copier(?: ca)?|copie ca', 'copy'], ['colle|coller|colle ca', 'paste'], ['coupe ca', 'cut'], ['selectionne tout|tout selectionner', 'all'], ['annule|annule ca|reviens avant', 'undo'], ['retablis|refais', 'redo'], ['enregistre|sauvegarde|enregistre (?:ca|le fichier)', 'save'], ['imprime(?: ca| la page)?', 'print'], ['zoome|zoom avant', 'zoomin'], ['dezoome|zoom arriere', 'zoomout'], ['eteins (?:l |les )?ecrans?', 'screenoff'], ['batterie|(?:il )?(?:te |me )?reste combien de batterie', 'battery'], ['(?:donne moi )?l etat|comment va|(?:la )?memoire|(?:la )?ram', 'state']];
      for (pi = 0; pi < HP.length; pi++) if (new RegExp('^(?:' + HP[pi][0] + ')$').test(hf)) return S(HP[pi][1]);
      if ((m = new RegExp('^(?:mets|regle|monte|baisse)\\s+(?:le\\s+)?(?:son|volume)\\s+(?:a|sur)\\s+' + N + '(?:\\s*(?:%|pour cent|pourcent))?$').exec(hf))) return S('volume', String(Math.max(0, Math.min(100, Math.round(num(m[1]))))));
      if ((m = /^(?:ouvre\s+)?(?:les\s+)?(?:reglages|parametres)(?:\s+(?:du|de|de la|des|d)?\s*(bluetooth|son|ecran|affichage|wifi|reseau|mises? a jour|applis?|applications?|souris|imprimantes?|batterie|fond d ecran))?$/.exec(hf))) return S('settings', m[1] || '');
      if ((m = /^(?:ecris|tape|note)\s+(?!sur\s|un message|a\s)(.+)$/.exec(hf))) return S('type', clean(ht.slice(hf.length - m[1].length)));
    }
    if (/^(?:scanne|scanner|lis|lire|regarde|ouvre|prends|c est quoi|qu est ce que c est|analyse|verifie|ajoute)\s+(?:moi\s+)?(?:ce|cet|un|le|la|mon|les)?\s*(?:lecteur (?:de )?)?(?:qr ?codes?|q r codes?|qr|code qr|cure code|code snap|snapcode)(?:\s.*)?$/.test(f)) return { do: 'scan' };
    // le téléphone
    var TP = [['(?:montre|affiche|ouvre)(?: moi)? (?:mes |les )notifications', 'notifs'], ['(?:ouvre|affiche|montre)(?: moi)? (?:les )?(?:reglages|raccourcis) rapides', 'quick']];
    if (!hpc) for (pi = 0; pi < TP.length; pi++) if (new RegExp('^(?:' + TP[pi][0] + ')$').test(f)) return { do: 'press', move: TP[pi][1], pc: false };
    if (!hpc && (m = /^(?:(?:ouvre|active|desactive|allume|eteins|coupe|mets|va dans)\s+)?(?:(?:les|le|la|l|mon|en)\s+)*(?:(?:reglages|parametres)\s*(?:(?:de|du|des|d)\s+)?(?:(?:la|l|le)\s+)?)?(bluetooth|wifi|wi fi|mode avion|avion|localisation|gps|luminosite|ecran|son|batterie|applis|applications|stockage|partage de connexion|telephone)?$/.exec(f)) && (/reglages|parametres/.test(f) || /bluetooth|wi ?fi|avion|localisation|gps|partage de connexion/.test(m[1] || ''))) return { do: 'phone', k: 'page', v: (m[1] || '').replace(/ /g, '') };
    if (/^(?:prends|fais|ouvre)\s+(?:moi\s+)?(?:une\s+|la\s+)?(?:photo|camera|appareil photo)$|^ouvre l appareil photo$/.test(f)) return { do: 'phone', k: 'camera' };
    if (/^(?:mets|passe)\s+(?:mon |le )?(?:telephone\s+)?(?:en\s+)?(?:mode\s+)?vibreur$/.test(f) || (tel && /^(?:mets|passe)\s+(?:en\s+)?vibreur$/.test(f))) return { do: 'phone', k: 'vibrate' };
    if (/^(?:remets|enleve le vibreur|remets la sonnerie|active la sonnerie|remets (?:mon |le )?telephone en sonnerie)$/.test(f)) return { do: 'phone', k: 'ring' };
    if (/^(?:fais sonner (?:mon |le )?telephone|(?:il est )?ou est mon telephone|trouve mon telephone|je (?:ne )?trouve (?:pas|plus) mon telephone)$/.test(f)) return { do: 'phone', k: 'find' };
    // « ils m'ont dit quoi sur Snap », « Tiziano m'a écrit quoi »
    if ((m = /^(?:(.+?)\s+)?(?:il |elle |ils |elles |on )?(?:m a|m ont|me)\s+(?:dit|ecrit|envoye|dit|raconte|repondu|veut|veulent)\s*(?:quoi)?(?:\s+de\s+beau)?(?:\s+(?:sur|par|dans)\s+(.+))?$/.exec(f)) && (/quoi/.test(f) || /^qu/.test(f)) || (m = /^()?(?:quoi de neuf|j ai (?:recu|eu) quoi|qui m a (?:ecrit|envoye un message|parle))(?:\s+(?:sur|par|dans)\s+(.+))?$/.exec(f))) {
      var ap2 = /(discord|tik ?tok|sms|texto|whats ?app|snap|insta|messenger|telegram)/.exec(m[2] || ''), w2 = (m[1] || '').replace(/^(?:dis moi |et |alors )+/, '');
      if (!/message|sms/.test(m[1] || '')) return { do: 'messages', app: ap2 ? ap2[1].replace('texto', 'sms').replace(' ', '') : '', who: /^(?:ils?|elles?|on|qui|qu|les gens|mes potes|mes amis|tout le monde|eux|qu est ce qu(?: ils?| elles?| on)?|c est quoi ce qu(?: ils?| elles?| on)?|ce qu(?: ils?| elles?| on)?|)$/.test(w2) ? '' : clean(t.slice(f.indexOf(w2), f.indexOf(w2) + w2.length)).replace(/^qu.est.ce que\s+/i, '') };
    }
    // TikTok, vidéos : « défile 14 TikTok », « like ce TikTok », « vidéo précédente »
    var VD = '(?:tik ?toks?|videos?|reels?|shorts?|posts?|publications?|photos?|storys?|stories|pages?|fois)', hm;
    if ((hm = new RegExp('^(?:defile|defiler|scrolle?|scroller|fais defiler|fais moi defiler|passe|passer|descends|saute)\\s+(?:de\\s+)?(?:les\\s+|la\\s+|le\\s+|des\\s+)?(?:' + N + ')?\\s*(?:prochaine?s?\\s+)?' + VD + '?(?:\\s+toutes\\s+les\\s+(\\d{1,2})\\s+secondes?)?$').exec(hf)) && (hm[1] || hm[2] || new RegExp('\\s' + VD).test(hf))) return { do: 'press', move: 'swipe', n: hm[2] && !hm[1] ? 50 : Math.max(1, Math.min(50, hm[1] ? num(hm[1]) || 1 : 1)), wait: Math.min(60, +hm[2] || 0), pc: hpc };
    // phrase plus longue : « défile TikTok s'il te plaît 5 TikTok comme ça sur mon téléphone »
    if (/^(?:tu\s+)?(?:defiles?|scrolles?|fais defiler)\s/.test(f) && f.length < 130 && !/\bmusique|chanson/.test(f)) { hm = new RegExp('(?:^|\\s)' + N + '\\s*(?:prochaine?s?\\s+)?' + VD).exec(f) || /\s(\d{1,2})(?=\s|$)/.exec(f); if (hm || /tik ?tok|video|reel|short/.test(f)) return { do: 'press', move: 'swipe', n: hm ? Math.max(1, Math.min(50, num(hm[1]) || 1)) : 1, wait: 0, pc: /(?:pc|ordi|ordinateur)(?:\s|$)/.test(f) }; }
    if (new RegExp('^(?:passe\\s+(?:a\\s+|au\\s+)?(?:la\\s+|l\\s+)?)?' + VD + '\\s+(?:suivante?|d apres|prochaine?)$').test(hf)) return { do: 'press', move: 'swipe', n: 1, wait: 0, pc: hpc };
    if (new RegExp('^(?:(?:remets|reviens a|retourne a|remonte a)\\s+)?(?:la\\s+|le\\s+|au\\s+|a la\\s+)?' + VD + '\\s+(?:precedente?|d avant)$').test(hf)) return { do: 'press', move: 'up', pc: hpc };
    if (new RegExp('^(?:like|liker|likes|laique|aime|mets (?:un )?(?:like|coeur|j aime)|mets un (?:like|coeur|j aime))(?:\\s+(?:a|sur))?(?:\\s+(?:ce|cette|le|la|l|cet))?(?:\\s+' + VD + ')?(?:\\s+la)?$').test(hf)) return { do: 'press', move: 'like', pc: hpc };
    if (/^(?:abonne (?:toi|moi)|suis (?:le|la|cette personne|ce compte|ce mec|cette fille)|follow)(?:\s+(?:a|au|la|le|lui|elle|ce|cette|compte|personne|chaine))*$/.test(hf)) return { do: 'press', move: 'follow', pc: hpc };
    if (/^(?:ouvre|affiche|montre|lis|va dans|va sur)\s+(?:moi\s+)?les\s+commentaires$/.test(hf)) return { do: 'press', move: 'comments', pc: hpc };
    if (new RegExp('^(?:enregistre|garde|mets)\\s+(?:ce|cette|la|le)\\s+' + VD + '(?:\\s+(?:en|dans mes|dans les)\\s+favoris)?$').test(hf)) return { do: 'press', move: 'fav', pc: hpc };
    if (new RegExp('^(?:(?:mets|met)\\s+)?(?:ce|cette|la|le)?\\s*' + VD + '\\s+(?:en\\s+)?(?:pause|lecture)$|^(?:pause|reprends)\\s+(?:la\\s+|le\\s+)' + VD + '$').test(hf)) return { do: 'press', move: 'play', pc: hpc };
    if (/^(?:fais|prends|fait)\s+(?:moi\s+)?(?:une\s+)?(?:capture(?: d ecran)?|screen|screenshot)$/.test(hf)) return { do: 'press', move: 'shot', pc: hpc };
    if (/^(?:verrouille|eteins)\s+(?:mon |le |l )?(?:telephone|ecran|ecran du telephone)$/.test(f) || (tel && /^verrouille$/.test(f))) return { do: 'press', move: 'lock', pc: false };
    if (/^(?:montre|affiche|ouvre)\s+(?:moi\s+)?(?:mes|les)\s+(?:applis|applications)\s+ouvertes$/.test(hf)) return { do: 'press', move: 'recents', pc: hpc };
    if (/^(?:deverrouille|debloque)\s+(?:mon |le )?(?:telephone|ecran)$|^(?:fais|mets|tape|entre)\s+(?:mon |le )code/.test(f)) return { do: 'say', text: "Je ne tape pas ton code : n'importe qui pourrait ouvrir ton téléphone en me parlant. Utilise le déverrouillage prolongé d'Android, et tes SMS partent même écran verrouillé." };
    if ((m = /^(?:appuie|appuyer|appuies|clique|cliquer|tape|touche|presse)\s+(?:sur\s+)?(?:le\s+|la\s+|l\s+)?(?:(?:bouton|touche|icone)\s+)?(?:(?:de|du|d)\s+)?(.+)$/.exec(hf))) return { do: 'press', q: clean(ht.slice(hf.length - m[1].length)), pc: hpc };
    if (/^(?:descends|descendre|defile|fais defiler|scrolle?|va plus bas|plus bas)(?:\s+(?:la page|l ecran|vers le bas|en bas|un peu))*$/.test(hf)) return { do: 'press', move: 'down', pc: hpc };
    if (/^(?:remonte|monte la page|va plus haut|plus haut|defile vers le haut)(?:\s+(?:la page|l ecran|un peu))*$/.test(hf)) return { do: 'press', move: 'up', pc: hpc };
    if (/^(?:retour|reviens|retourne|va|fais)?\s*(?:en arriere|retour|page precedente|a la page precedente)$/.test(hf)) return { do: 'press', move: 'back', pc: hpc };
    if (/^(?:va|reviens|retourne|retour)\s+(?:a|sur|au)\s+(?:l\s+)?(?:accueil|ecran d accueil|menu du telephone)$/.test(hf)) return { do: 'press', move: 'home', pc: hpc };
    // « fais-moi un serveur Discord gaming qui s'appelle NØX »
    if ((m = /^(?:fais|fait|cree|creer|faire|construis|fabrique|prepare|monte|genere|je veux|j ai envie d)\s+(?:moi\s+|nous\s+)?(?:un\s+|le\s+|mon\s+)?(?:nouveau\s+)?(?:serveur|serveurs|server)\s+discord\b\s*(.*)$/.exec(f))) {
      var sv = m[1] ? tail(1) : '', sf = flat(sv), nn = /(?:^|\s)(?:qui s appelle|appele|nomme|avec le nom|qui se nomme)\s+(.+)$/.exec(sf), th = sf, nom = '';
      if (nn) { nom = clean(sv.slice(sf.length - nn[1].length)); th = sf.slice(0, nn.index); }
      return { do: 'server', name: nom, theme: th.trim().replace(/^(?:pour|sur le theme|sur|de|du|d|type|style|genre)\s+/, '').trim() };
    }
    if (/^(?:c est bon |c est fait |voila )?(?:le |mon )?serveur (?:discord )?(?:est )?(?:cree|pret|fait)$/.test(f)) return { do: 'serverok' };
    // modes : « mets-moi en mode travail », « ajoute Spotify au mode travail »
    var KM = '(?:mode|position|session|ambiance|config|configuration|setup|espace|environnement)', mo = f.replace(/\s+(?:sur|depuis|dans)\s+(?:mon\s+|le\s+|l\s+)?(?:pc|p c|ordi|ordinateur)$/, '');
    if ((m = new RegExp('^(ajoute|rajoute|mets|enleve|retire|supprime)\\s+(.+?)\\s+(?:au|a la|a l|dans le|dans la|dans|du|de la|de l|de)\\s+(?:mon\\s+|ma\\s+)?' + KM + '\\s+(?:de\\s+|du\\s+|d\\s+)?(.+)$').exec(mo))) return { do: 'modeedit', add: !/^(enleve|retire|supprime)/.test(m[1]), item: clean(t.slice(f.indexOf(m[2], m[1].length), f.indexOf(m[2], m[1].length) + m[2].length)), name: clean(t.slice(mo.length - m[3].length, mo.length)) };
    if ((m = new RegExp('^(?:(?:mets?|passe|active|lance|ouvre|demarre|allume)\\s+)?(?:(?:moi|nous|toi|le|la|l|mon|ma|en|un|une|dans|truc|genre|de)\\s+)*' + KM + '\\s+(?:de\\s+|du\\s+|d\\s+)?(.+)$').exec(mo)) && !/^avion$/.test(m[1])) return { do: 'mode', name: clean(t.slice(mo.length - m[1].length, mo.length)) };
    // sites : « ouvre le site lesoir.be », « va sur le soir point be »
    m = /^(?:ouvre|va\s+sur|vas\s+sur|lance|affiche)\s+(?:le\s+site\s+(?:de\s+|du\s+)?)?(.+?)(\s+sur\s+(?:mon\s+|le\s+)?(?:pc|p c|ordi|ordinateur))?$/.exec(f);
    if (m) { var nm = m[1].replace(/\s+(?:point|dot)\s+/g, '.').replace(/\s+/g, ''), isSite = /^(?:ouvre|va\s+sur|vas\s+sur|lance|affiche)\s+le\s+site\s/.test(f); if (/^[a-z0-9.]+\.(com|be|fr|net|org|tv|io|eu|gg|lol|app)$/.test(nm)) return { do: 'site', url: nm, pc: !!m[2], tel: tel }; if (isSite) return { do: 'site', name: clean(t.slice(f.indexOf(m[1], 10), f.indexOf(m[1], 10) + m[1].length)), pc: !!m[2] }; }
    // chercher dans une appli : « ouvre Netflix et mets Maman j'ai raté l'avion », « mets ce film sur Netflix »
    var pcEnd = /\s+(?:sur|depuis|dans)\s+(?:mon\s+|le\s+|l\s+)?(?:pc|p c|ordi|ordinateur)(?=$|\s+et\s)/.exec(f), f2 = f, t2 = t, sm;
    if (pcEnd) { f2 = f.slice(0, pcEnd.index) + f.slice(pcEnd.index + pcEnd[0].length); t2 = t.slice(0, pcEnd.index) + t.slice(pcEnd.index + pcEnd[0].length); }
    var AP = '(netflix|you ?tube|(?:amazon )?prime(?: video)?|disney(?: plus| ?\\+)?|twitch|kick|tik ?tok|spotify|crunchyroll|google maps|maps|google|play ?store|amazon)', LK = '(?:mets?|mais|cherche|recherche|lance|joue|regarde|trouve|affiche)(?:\\s+moi)?', FL = '(?:(?:le|un|la|une)\\s+(?:film|serie|video|chaine|live|jeu|appli)\\s+(?!d[eu]\\s)|(?:le|un)\\s+film\\s+)?';
    function found(app, q) { q = clean(q); return q ? { do: 'find', tel: tel, app: key(app).replace(/^amazonprime.*|^prime.*/, 'prime').replace(/^disney.*/, 'disney').replace(/^googlemaps$/, 'maps'), q: q, pc: !!pcEnd } : null; }
    function cut(g) { return t2.slice(f2.length - g.length); }
    if ((sm = new RegExp('^(?:ouvre|lance|va\\s+sur|vas\\s+sur|allume|demarre|mets)\\s+(?:sur\\s+)?(?:l\\s+appli\\s+)?' + AP + '\\s+(?:et|puis|et puis)\\s+' + LK + '\\s+' + FL + '(.+)$').exec(f2))) return found(sm[1], cut(sm[2]));
    if ((sm = new RegExp('^' + LK + '\\s+sur\\s+' + AP + '\\s+' + FL + '(.+)$').exec(f2))) return found(sm[1], cut(sm[2]));
    if ((sm = new RegExp('^(?:ouvre|' + LK + ')\\s+' + FL + '(.+?)\\s+(?:sur|dans)\\s+' + AP + '$').exec(f2))) { var at = f2.lastIndexOf(sm[1] + f2.slice(f2.indexOf(sm[1], 3) + sm[1].length)); at = f2.indexOf(sm[1], sm[0].length - sm[0].replace(new RegExp('^(?:ouvre|' + LK + ')\\s+' + FL), '').length); return found(sm[2], t2.slice(at, at + sm[1].length)); }
    if ((sm = /^(?:cherche|recherche)(?:\s+moi)?\s+(.+?)(?:\s+sur\s+internet)?$/.exec(f2))) return found('google', cut(f2.slice(f2.indexOf(sm[1], 7))).replace(/\s+sur\s+internet$/i, ''));
    if ((sm = /^(?:emmene\s+(?:moi|nous)|itineraire|guide\s+moi|route|navigue)\s+(?:jusqu\s+)?(?:a\s+la|a\s+l|a|au|aux|chez|vers|pour)\s+(.+)$/.exec(f2))) return found('nav', cut(sm[1]));
    var onPc = /\s+(?:sur|depuis|dans|avec|de|du)\s+(?:mon\s+|le\s+|l\s+)?(?:pc|p c|ordi|ordinateur)$/.exec(f);
    if (onPc) {
      var fp = f.slice(0, onPc.index), pw = function (c, a) { return { do: 'pccmd', c: c, a: a || '' }; }, pm;
      if (/(monte|augmente|plus fort)/.test(fp)) return pw('vol', '+'); if (/(baisse|diminue|moins fort)/.test(fp)) return pw('vol', '-'); if (/^(coupe|remets)\s+le\s+son/.test(fp)) return pw('vol', '0');
      if (/(pause|play|lecture|reprends|arrete la musique|stop)/.test(fp)) return pw('media', 'play'); if (/(suivant|prochain)/.test(fp)) return pw('media', 'next'); if (/precedent/.test(fp)) return pw('media', 'prev');
      if ((pm = /^(?:ferme|quitte)\s+(?:le\s+jeu\s+|l\s+appli\s+)?(.+)$/.exec(fp))) return pw('close', clean(t.slice(onPc.index - pm[1].length, onPc.index)));
      if ((pm = /^(?:ouvre|lance|mets|demarre|allume|joue\s+a|va\s+sur)\s+(?:le\s+jeu\s+|l\s+appli\s+)?(.+)$/.exec(fp))) return pw('open', clean(t.slice(onPc.index - pm[1].length, onPc.index)));
    }
    if (has(/^(stop|arrete|tais toi|silence|chut|pause|mets\s+(la\s+)?(en\s+)?pause|coupe|eteins)(\s+(tout|toi|la|le|en|musique|son|pause|chanson))*$/)) return { do: 'stop' };
    if (has(/^(reprends?|remets?|continue)(\s+(la musique|le son|la chanson|la lecture))?$/)) return { do: 'resume' };
    if (has(/(^|\s)(suivante?|prochaine)$|^(passe|change)(\s+(a la|cette|la|de)\s+(suite|musique|chanson))?$|^next$/)) return { do: 'next' };
    if (has(/(chanson|musique|son|titre) (precedente?|d avant)$|^precedente?$/)) return { do: 'prev' };
    if (has(/(c est quoi|quelle est|comment s appelle).{0,12}(musique|chanson|son|titre)$/)) return { do: 'nowplaying' };
    if (has(new RegExp('volume.*?\\s' + N + '|(?:son)\\s+a\\s+' + N))) return { do: 'volume', to: num(m[1] || m[2]) };
    if (has(/^(monte|augmente|plus fort|mets\s+plus fort)/)) return { do: 'volume', by: 15 };
    if (has(/^(baisse|diminue|moins fort|mets\s+moins fort)/)) return { do: 'volume', by: -15 };

    m = /^(allume|demarre|reveille|lance|ouvre|mets|eteins|arrete|coupe)\s+(?:(?:moi|ma|la|mon|le)\s+)*(?:play ?station|play|p ?s ?(?=[45]|cinq|quatre|$)|console)\s*(4|5|quatre|cinq)?$/.exec(f);
    if (m) return /^(eteins|arrete|coupe)/.test(m[1]) ? { do: 'psoff' } : { do: 'ps', n: /4|quatre/.test(m[2] || '') ? 4 : /5|cinq/.test(m[2] || '') ? 5 : 0 };
    if (has(/(allume|demarre|reveille|lance)\s+(mon|le|l|ma|la)\s+(pc|p c|ordi|ordinateur|tour|gaming)(\s|$)/)) return { do: 'pc' };
    if (has(/(eteins|arrete|redemarre|verrouille|mets)\s+(?:mon|le|l)\s+(?:pc|p c|ordi|ordinateur)(\s+en veille)?/)) return m[2] ? { do: 'pccmd', c: 'sleep' } : m[1] === 'mets' ? { do: 'ask', text: clean(raw) } : { do: 'pccmd', c: { eteins: 'off', arrete: 'off', redemarre: 'restart', verrouille: 'lock' }[m[1]] };
    if (has(/^(allume|mets|eteins|coupe|arrete)\s+(la\s+|le\s+|ma\s+)?(lampe|torche|lumiere|flash)/)) return { do: 'torch', on: /^(allume|mets)/.test(f) };

    if (has(/rappelle\s+moi\s+(?:dans\s+(.+?)\s+)?(?:de|d|qu|que)\s+(.+)$/)) { var d0 = duration(f); if (d0) { var what = tail(2), k = flat(what).search(/\s+dans\s+\S+\s*(heure|minute|seconde|h|min)/); if (k > 0) what = what.slice(0, k); return { do: 'timer', sec: d0, label: clean(what) }; } }
    if (/(minuteur|timer|chrono|compte a rebours)/.test(f)) { if (/^(arrete|annule|stop|supprime)/.test(f)) return { do: 'timeroff' }; return { do: 'timer', sec: duration(f) }; }
    if (/(reveil|alarme|reveille\s+moi)/.test(f)) {
      if (has(new RegExp('(?:^|\\s)' + N + '\\s*(?:h|heures?|:)?\\s*(\\d{1,2}|et demie?|et quart|moins le quart)?(?:\\s+(du matin|du soir|de l apres midi))?\\s*$')) || has(new RegExp('a\\s+' + N + '\\s*(?:h|heures?|:)?\\s*(\\d{1,2}|et demie?|et quart|moins le quart)?'))) {
        var hh = num(m[1]), mm = !m[2] ? 0 : /demi/.test(m[2]) ? 30 : /et quart/.test(m[2]) ? 15 : /moins/.test(m[2]) ? 45 : +m[2];
        if (m[2] && /moins/.test(m[2])) hh--; if (/du soir|apres midi/.test(f) && hh < 12) hh += 12;
        if (hh >= 0 && hh < 24 && mm < 60) return { do: 'alarm', h: hh, m: mm };
      }
      if (/^(mets|programme|regle|reveille)/.test(f)) return { do: 'alarm' };
    }

    if (has(/^(?:reponds|dis|ecris|envoie)(?:\s+(?:un message|lui))?\s+(?:a ma place|toi meme|toute seule)(?:\s+(?:a|au|sur)\s+(.+))?$/)) return { do: 'reply', to: m[1] ? tail(1) : '', auto: true };
    if (has(/^(?:reponds|ecris|envoie|envoyer|ecrire)(?:\s+(?:un\s+)?(?:message|sms|texto))?(?:\s+(.+))?$/)) return { do: 'reply', to: m[1] ? tail(1) : '' };
    if (has(/^dis\s+(a\s+.+?\s+(?:que|qu)\s+.+)$/)) return { do: 'reply', to: tail(1) };
    if (/(message|sms|texto|notif|(^|\s)snaps?(\s|$))/.test(f) && !/^(envoie|ecris|reponds|ouvre|lance|mets|allume|va|vas|dis\s+a)\s/.test(f) && (/^(lis|relis|regarde|montre|verifie|check|dis|est ce|j ai|il y a|qui|quel|c est quoi|y a)/.test(f) || /(a dit quoi|dit quoi|ecrit quoi|envoye quoi|veut quoi|m a (envoye|ecrit|dit)|qu est ce qu|messages?\s*\?*$|notifications?$|sms$)/.test(f))) {
      var ma = /(discord|tiktok|sms|texto|whatsapp|snap|insta|messenger)/.exec(f), who = '', mw;
      mw = /(?:messages?|sms|textos?|snaps?|notifs?|notifications?)\s+(?:de|d|a)\s+(?!discord|tiktok|sms|whatsapp|snap|insta|messenger|la\s|le\s)([a-z0-9_]+)/.exec(f) || /(?:^|\s)([a-z0-9_]{3,})\s+(?:il\s+|elle\s+)?(?:m a|a)\s+(?:envoye|ecrit|dit)/.exec(f) || /(?:qu est ce qu|ce qu)\s*(?:a|e)?\s*(?:dit|ecrit|envoye)\s+([a-z0-9_]{3,})/.exec(f);
      if (mw && !/^(qui|que|quoi|quel|elle|message|messages|sms|discord|tiktok|whatsapp|snap|snapchat|insta|messenger|ils|qu)$/.test(mw[1])) who = clean(t.slice(f.indexOf(mw[1], mw.index), f.indexOf(mw[1], mw.index) + mw[1].length));
      return { do: 'messages', app: ma ? ma[1].replace('texto', 'sms') : '', who: who };
    }

    if (/quelle heure|l heure qu il est|^(dis\s+)?(moi\s+)?l heure$|donne\s+(moi\s+)?l heure/.test(f) && !/ a (new|tokyo|londres|los)/.test(f)) return { do: 'time' };
    if (/quel(le)? (jour|date)|on est (le combien|quel)|la date/.test(f) && f.length < 45) return { do: 'date' };
    if (/meteo|quel temps|va t il pleuvoir|il va pleuvoir|quelle temperature|il fait combien/.test(f)) { m = /\s(?:a|au|en)\s+(?!demain|aujourd)([^?]+?)(\s+(?:demain|aujourd hui|ce soir))?$/.exec(f); var city = ''; if (m) { var st = m.index + m[0].indexOf(m[1]); city = clean(t.slice(st, st + m[1].length)); } return { do: 'weather', day: /demain/.test(f) ? 1 : 0, city: city }; }
    if (/batterie/.test(f)) return { do: 'battery' };
    if (/pile ou face/.test(f)) return { do: 'coin' };
    if (/lance (un|le|les|deux)\s+des?$/.test(f)) return { do: 'dice' };
    if (/blague|fais\s+(moi\s+)?rire/.test(f)) return { do: 'joke' };
    if (has(/^ajoute\s+(.+?)\s+(?:a|sur|dans)\s+(?:la|ma)\s+liste/)) { var a0 = f.indexOf(m[1], 6); return { do: 'listadd', item: clean(t.slice(a0, a0 + m[1].length)) }; }
    if (/^(vide|efface|supprime).*liste/.test(f)) return { do: 'listclear' };
    if (/(lis|dis|c est quoi|qu est ce qu|montre).*liste/.test(f)) return { do: 'list' };
    if (has(new RegExp('(?:combien (?:font|fait|ca fait)|calcule|ca fait combien)\\s+' + N + '\\s*(plus|\\+|moins|fois|x|multiplie par|\\*|×|divise par|sur|/)\\s*' + N + '$'))) {
      var x = num(m[1]), y = num(m[3]), o = m[2]; return { do: 'say', text: calc(x, y, o) };
    }
    if (/^(qui es tu|tu es qui|t es qui|comment tu t appelles|c est quoi ton nom)/.test(f)) return { do: 'say', text: "Je suis Nora, ton assistante. C'est math 02 35 qui m'a faite." };
    if (/^(tu sais faire quoi|qu est ce que tu sais faire|aide|que sais tu faire)/.test(f)) return { do: 'help' };

    if (has(/^(?:appelle|telephone|appeler|telephoner)\s+(?:a\s+)?(.+)$/)) return { do: 'call', to: tail(1) };
    if (has(/^(?:mets?|joue|lance|balance)\s+(?:moi\s+|nous\s+)?mes\s+(?:likes?|sons|musiques|favoris|sons likes)/)) return { do: 'likes' };
    if (has(/^(?:ouvre|allume|demarre|va\s+sur|aller\s+sur|vas\s+sur)\s+(?:moi\s+)?(?:l\s+appli(?:cation)?\s+)?(.+)$/)) return { do: 'open', app: tail(1), tel: tel };
    if (has(/^(mets?|mais|met|joue|lance|balance|passe|ecouter|je veux ecouter|j ai envie d ecouter)\s+(?:moi\s+|nous\s+)?(.+)$/)) {
      var verb = m[1], q = m[2], w = /^(?:(?:de la|du|une?|la|le|les|des)\s+)?(?:musiques?|sons?|chansons?|titres?|morceaux?)(?:\s+(?:de la|de l|de|du|d|qui s appelle|des))?(?:\s+|$)|^(?:du|de la|de l)\s+/.exec(q);
      q = clean(t.slice(f.length - q.length + (w ? w[0].length : 0))).replace(/\s+(?:sur|avec|dans)\s+(?:sound\s?cloud|spotify)$/i, '');
      if (/^(sur\s+)?(sound\s?cloud|spotify)$/i.test(q)) q = '';
      if (verb === 'mais' && f.length > 45) return { do: 'ask', text: clean(raw) };
      if (tel && verb === 'lance' && !w) return { do: 'open', app: q, tel: true };
      return { do: 'play', q: q, app: verb === 'lance' && !w ? q : '' };
    }
    return { do: 'ask', text: clean(raw) };
  }
  // « ouvre Snap et monte le son » -> deux ordres, seulement si chaque morceau est vraiment un ordre
  var ALONE = { open: 1, torch: 1, volume: 1, play: 1, likes: 1, pc: 1, pccmd: 1, timer: 1, alarm: 1, time: 1, date: 1, battery: 1, weather: 1, find: 1, site: 1, mode: 1, ps: 1, server: 1, press: 1, phone: 1, scan: 1, stop: 1, next: 1, messages: 1, listadd: 1, coin: 1, joke: 1 };
  function split(raw) {
    var one = understand(raw); if (one.do === 'reply' || one.do === 'find' || (one.do === 'timer' && one.label)) return [raw];
    var p = raw.split(/\s*(?:,\s*)?(?:\s(?:et puis|et après|et ensuite|puis|ensuite|et)\s)\s*/i).filter(Boolean); if (p.length < 2 || p.length > 5) return [raw];
    return p.every(function (x) { var f = flat(clean(x)); return ALONE[understand(x).do] && /^(ouvre|lance|mets|joue|allume|eteins|monte|baisse|coupe|demarre|ferme|lis|ajoute|cherche|dis|donne|stop|arrete|va|verrouille|redemarre|minuteur|mode|passe|active|reveille|quelle|meteo)/.test(f); }) ? p : [raw];
  }
  function calc(x, y, o) { var r = /plus|\+/.test(o) ? x + y : /moins/.test(o) ? x - y : /fois|x|mult|\*|×/.test(o) ? x * y : y === 0 ? null : x / y; return r === null ? "On ne peut pas diviser par zéro." : 'Ça fait ' + String(Math.round(r * 1000) / 1000).replace('.', ',') + '.'; }
  // "à Tiziano que j'arrive" + messages reçus -> à qui et quoi
  function target(to, msgs) {
    var t = clean(to), f = flat(t), list = msgs.slice().sort(function (a, b) { return b.time - a.time; }), m, best = null, len = 0;
    m = /^(?:a|au|sur)\s+/.exec(f); var off = m ? m[0].length : 0;
    function body(i) { var r = t.slice(i), g = /^\s*(?:(?:sur|dans)\s+\S+\s*)?(?:(?:pour\s+(?:lui\s+)?dire\s+)?(?:(?:que|qu)\s+|de\s+|:|,)?)?\s*/.exec(flat(r)); return clean(r.slice(g ? g[0].length : 0)); }
    if ((m = /^(?:au\s+)?(?:dernier(?:\s+message)?|sur\s+(\S+)|lui)(?=\s|$)/.exec(f))) {
      var ap = m[1]; best = list.filter(function (x) { return !ap || flat(x.app).replace(/\s/g, '').indexOf(ap) >= 0; })[0];
      return { msg: best || null, text: body(m[0].length), named: ap || '' };
    }
    if (!off) return { msg: list[0] || null, text: body(0), named: '' };
    list.forEach(function (x) {
      var n = flat(x.from).replace(/[^a-z0-9 ]/g, ' ').trim(), opts = [n, n.split(/\s+/)[0]];
      opts.forEach(function (o) { if (o.length > 1 && o.length > len && f.substr(off, o.length) === o && !/[a-z0-9]/.test(f[off + o.length] || ' ')) { best = x; len = o.length; } });
    });
    return { msg: best, text: best ? body(off + len) : '', named: clean(t.slice(off).split(/\s+(?:que|qu')/)[0]) };
  }
  // ressemblance entre deux noms, à l'oreille : « fixera » -> « Flixora »
  function key(s) { return flat(s).replace(/[^a-z0-9]/g, ''); }
  function sound(s) { return key(s).replace(/ph/g, 'f').replace(/qu|ck|c(?=[aouklr]|$)|q/g, 'k').replace(/y/g, 'i').replace(/z/g, 's').replace(/(eau|au)/g, 'o').replace(/h/g, '').replace(/(.)\1/g, '$1'); }
  function near(a, b) { a = sound(a); b = sound(b); if (!a || !b) return 0; var p = [], i, j; for (j = 0; j <= b.length; j++) p[j] = j; for (i = 1; i <= a.length; i++) { var d = p[0]; p[0] = i; for (j = 1; j <= b.length; j++) { var t = p[j]; p[j] = Math.min(p[j] + 1, p[j - 1] + 1, d + (a[i - 1] === b[j - 1] ? 0 : 1)); d = t; } } return 1 - p[b.length] / Math.max(a.length, b.length); }
  function match(name, list, min) {
    var q = key(name), best = null, s = 0; if (q.length < 2) return null;
    list.forEach(function (x) { var k = key(x), v = k === q ? 3 : q.length > 2 && k.indexOf(q) === 0 ? 2 - k.length / 1000 : q.length > 3 && k.indexOf(q) > 0 ? 1.5 - k.length / 1000 : near(name, x); if (v > s) { s = v; best = x; } });
    return s >= (min || .65) ? best : null;
  }
  function yes(s) { return /^(oui|ouais|ok|vas y|envoie|c est bon|yes|d accord|go|exactement|parfait|confirme|bien sur|yep|allez|envoyer|je confirme)(\s|$)/.test(flat(clean(s))); }
  function no(s) { return /^(non|annule|laisse|pas|stop|nan)(\s|$)/.test(flat(clean(s))); }
  root.Brain = { understand: understand, wake: wake, flat: flat, clean: clean, target: target, match: match, split: split, yes: yes, no: no };
})(typeof window === 'undefined' ? module.exports : window);
