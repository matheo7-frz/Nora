<img src="logo.png" width="160" alt="Logo de Nora">

# Nora

Mon assistante vocale en français, sur téléphone Android et sur PC Windows. Fait par math_0235.

## Installer

1. **Téléphone** : télécharge [`dist/Nora.apk`](dist/Nora.apk) et ouvre-le.
2. **PC** : installe [Python](https://www.python.org/downloads/), puis télécharge [`dist/Nora.pyw`](dist/Nora.pyw) et double-clique dessus.
3. Ouvre Nora sur le téléphone : un code s'affiche. Tape-le dans Nora sur le PC.

Tout se règle sur le PC : cerveau, voix, Discord, SoundCloud, ville.

## Parler à Nora

Dis « **Dis Nora** », attends le petit son, puis parle.

| Tu dis | Internet |
|---|---|
| Quelle heure est-il ? On est quel jour ? | Non |
| Mets un minuteur de 10 minutes | Non |
| Allume la lampe, monte le son | Non |
| Allume mon PC, éteins mon PC, lance Fortnite sur mon PC, ferme Fortnite sur mon PC, monte le son de mon PC | Non, juste le wifi de la maison |
| Mets Angerfist, suivante, mets mes likes | Oui (SoundCloud) |
| Quel temps fait-il ? | Oui |
| Ouvre Facebook, va sur Snap | Non |
| Envoie un message à maman pour lui dire que j'arrive (SMS prêt, tu touches Envoyer) | Non |
| Fais-moi un serveur Discord gaming qui s'appelle NØX | Oui |
| Envoie un message à maman que j'arrive | Oui (réseau mobile) |
| Coupe l'appel Discord, coupe mon micro, décroche | Oui |
| Appuie sur Suivant | Non |
| Allume ma PlayStation (en mode repos) | Non, juste le wifi de la maison |
| Mets-moi en mode travail (ouvre Claude, Discord… à régler sur le PC, page Modes) | Non |
| N'importe quelle question | Oui (Gemini ou Claude) |

## Mises à jour

Le PC se met à jour tout seul. Sur le téléphone, un bouton « Mettre à jour Nora » apparaît.

## Messages et appels

Le module `Nora-Messages.apk` lit les messages à voix haute et dit qui appelle. Il s'installe par câble ou par wifi depuis Nora sur le PC, page **Messages**.

## Vie privée

- Les messages lus ne quittent pas le téléphone, sauf si tu demandes à Nora d'inventer une réponse : le message part alors à l'IA.

- « Dis Nora » est reconnu dans le téléphone. Aucun son n'est enregistré.
- Quand il y a internet, la phrase dite après passe par la reconnaissance vocale du téléphone (Google).
- Les clés vont du PC au téléphone par un lien chiffré, sans passer par internet.

## Fabriquer

`NORA_CLE=motdepasse ./build.sh`, avec `nora.keystore` à côté. **Ne mets jamais ce fichier ni les clés sur GitHub.**

Utilise [Vosk](https://github.com/alphacep/vosk-api) (Alpha Cephei, licence Apache 2.0).
