package be.math0235.nora.mains;
import java.text.Normalizer;
import java.util.Locale;
/** Ce que Nora ne touche jamais, et comment elle reconnaît un bouton. Sans Android, pour pouvoir le tester. */
final class Safe {
    static String flat(CharSequence s) { return s == null ? "" : Normalizer.normalize(s, Normalizer.Form.NFD).replaceAll("\\p{M}", "").toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9+]+", " ").trim(); }
    /** Banque, paiement, mots de passe, réglages, installation : interdit. */
    static boolean app(String pkg) { return pkg != null && !pkg.isEmpty() && !pkg.toLowerCase(Locale.ROOT).matches(".*(bank|banq|belfius|bnp|fortis|\\bing\\b|\\.ing\\.|kbc|cbc|argenta|crelan|beobank|revolut|n26|wise|paypal|payconiq|bancontact|wallet|coinbase|binance|crypto|itsme|authenticator|password|bitwarden|1password|lastpass|keepass|walletnfcrel|com\\.android\\.settings|packageinstaller|permissioncontroller|com\\.android\\.vending|systemmanager|be\\.math0235\\.nora).*"); }
    static boolean label(String l) { return !flat(l).matches(".*\\b(payer|paye|paiement|acheter|achat|commander|virement|virer|pay|buy|purchase|order now|s abonner et payer|mot de passe|password)\\b.*"); }
    /** 4 : pareil, 3 : commence par, 2 : contient le mot, 0 : non. */
    static int score(String want, String have) {
        if (want.isEmpty() || have.isEmpty() || have.length() > 120) return 0; if (have.equals(want)) return 4;
        if (have.startsWith(want + " ")) return 3; return (" " + have + " ").contains(" " + want + " ") ? 2 : 0;
    }
}
