package be.math0235.nora.mains;
import java.text.Normalizer;
import java.util.*;
/** Ce que Nora ne touche jamais, et comment elle reconnaît un bouton. Sans Android, pour pouvoir le tester. */
final class Safe {
    static String flat(CharSequence s) { return s == null ? "" : Normalizer.normalize(s, Normalizer.Form.NFD).replaceAll("\\p{M}", "").toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9+]+", " ").trim(); }
    /** Banque, paiement, mots de passe, réglages, installation : interdit. */
    static boolean app(String pkg) { return pkg != null && !pkg.isEmpty() && !pkg.toLowerCase(Locale.ROOT).matches(".*(bank|banq|belfius|bnp|fortis|\\bing\\b|\\.ing\\.|kbc|cbc|argenta|crelan|beobank|revolut|n26|wise|paypal|payconiq|bancontact|wallet|coinbase|binance|crypto|itsme|authenticator|password|bitwarden|1password|lastpass|keepass|walletnfcrel|com\\.android\\.settings|packageinstaller|permissioncontroller|com\\.android\\.vending|systemmanager|be\\.math0235\\.nora).*"); }
    static boolean label(String l) { return !flat(l).matches(".*\\b(payer|paye|paiement|acheter|achat|commander|virement|virer|pay|buy|purchase|order now|s abonner et payer|mot de passe|password)\\b.*"); }
    /** Les boutons que chaque appli nomme à sa façon : [à toucher, déjà fait]. */
    static final Map<String, String[]> WORDS = new HashMap<String, String[]>();
    static {
        WORDS.put("like", new String[]{"(j aime|aimer|like|mettre un j aime|attribuer un j aime)( (a |cette |la |ce |le |this |the )?(video|photo|post|publication|reel|image|contenu|bouton|button))?( [0-9].*)?|like video.*|aimer cette video.*|j aime cette video.*|attribuer un j aime.*", "(je n aime plus|ne plus aimer|unlike|retirer (le |un )?j aime|annuler (le |la mention )?j aime|video aimee|liked)( .*)?"});
        WORDS.put("follow", new String[]{"(suivre|s abonner|follow|subscribe)( .{1,40})?", "(abonne|abonnee|abonnes|suivi|suivis|suivie|following|subscribed|ne plus suivre|se desabonner|unfollow)( .*)?"});
        WORDS.put("comments", new String[]{"(commentaires?|commenter|comments?|lire ou ajouter des commentaires|read or add comments|afficher les commentaires)( [0-9].*)?|(lire ou ajouter|read or add).*comment.*|voir les .*commentaires", "$^"});
        WORDS.put("fav", new String[]{"(enregistrer|ajouter aux favoris|favoris|save|add to favorites|ajouter cette video aux favoris|ajouter ou retirer cette video des favoris)( .*)?", "(retirer des favoris|supprimer des favoris|remove from favorites|enregistre|saved|unsave)( .*)?"});
        WORDS.put("play", new String[]{"(pause|lecture|lire|play|mettre en pause|lire la video|suspendre la video|pause video|play video|video)", "$^"});
    }
    /** 2 : c'est lui, 1 : peut-être, -1 : déjà fait, 0 : non. */
    static int know(String what, String have) { if (have.isEmpty() || have.length() > 120) return 0; String[] w = WORDS.get(what); return have.matches(w[1]) ? -1 : !have.matches(w[0]) ? 0 : have.matches(".*(video|photo|post|publication|commentaires?).*") ? 2 : 1; }
    /** 4 : pareil, 3 : commence par, 2 : contient le mot, 0 : non. */
    static int score(String want, String have) {
        if (want.isEmpty() || have.isEmpty() || have.length() > 120) return 0; if (have.equals(want)) return 4;
        if (have.startsWith(want + " ")) return 3; return (" " + have + " ").contains(" " + want + " ") ? 2 : 0;
    }
}
