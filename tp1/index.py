"""CryptoBox - brique 1 : Cesar, Substitution, Transposition par colonnes.
Aucune bibliotheque de cryptographie. Lettres majuscules A-Z uniquement."""

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ---------- Validation ----------
def verifier_texte(t):
    if not t or not all(c in ALPHA for c in t):
        raise ValueError("Le texte doit contenir uniquement des lettres A-Z majuscules.")


def verifier_cle_substitution(cle):
    if len(cle) != 26 or sorted(cle) != list(ALPHA):
        raise ValueError("La cle de substitution doit contenir les 26 lettres, une fois chacune.")


def verifier_motcle(mot):
    verifier_texte(mot)


# ---------- Cesar ----------
def cesar_chiffrer(m, k):
    verifier_texte(m)
    return "".join(ALPHA[(ALPHA.index(c) + k) % 26] for c in m)


def cesar_dechiffrer(c, k):
    verifier_texte(c)
    return "".join(ALPHA[(ALPHA.index(x) - k) % 26] for x in c)


def cesar_force_brute(c):
    """Teste les 25 cles (1 a 25), retourne une liste de (k, texte)."""
    return [(k, cesar_dechiffrer(c, k)) for k in range(1, 26)]


# ---------- Substitution ----------
def substitution_chiffrer(m, cle):
    verifier_texte(m)
    verifier_cle_substitution(cle)
    return "".join(cle[ALPHA.index(c)] for c in m)


def substitution_dechiffrer(c, cle):
    verifier_texte(c)
    verifier_cle_substitution(cle)
    return "".join(ALPHA[cle.index(x)] for x in c)


# ---------- Transposition par colonnes ----------
def _ordre_colonnes(mot):
    """Indices des colonnes dans l'ordre alphabetique du mot-cle
    (egalite : de gauche a droite)."""
    return sorted(range(len(mot)), key=lambda i: (mot[i], i))


def transposition_chiffrer(m, mot):
    verifier_texte(m)
    verifier_motcle(mot)
    n = len(mot)
    while len(m) % n:
        m += "X"
    lignes = [m[i:i + n] for i in range(0, len(m), n)]
    return "".join("".join(l[col] for l in lignes) for col in _ordre_colonnes(mot))


def transposition_dechiffrer(c, mot):
    verifier_texte(c)
    verifier_motcle(mot)
    n = len(mot)
    if len(c) % n:
        raise ValueError("Longueur du chiffre incompatible avec le mot-cle.")
    nb_lignes = len(c) // n
    colonnes = {}
    for rang, col in enumerate(_ordre_colonnes(mot)):
        colonnes[col] = c[rang * nb_lignes:(rang + 1) * nb_lignes]
    return "".join(colonnes[col][r] for r in range(nb_lignes) for col in range(n))


# ---------- Tests ----------
def tests():
    assert cesar_chiffrer("BONJOUR", 3) == "ERQMRXU"
    assert substitution_chiffrer("ATTAQUE", "QWERTYUIOPASDFGHJKLZXCVBNM") == "QZZQJXT"
    assert transposition_chiffrer("RENDEZVOUSAMIDI", "PORTE") == "ESIEVMRZANOIDUD"
    assert cesar_dechiffrer("ERQMRXU", 3) == "BONJOUR"
    assert transposition_dechiffrer("ESIEVMRZANOIDUD", "PORTE") == "RENDEZVOUSAMIDI"
    print("Tous les tests passent.")


# ---------- Challenge ----------
def challenge():
    message = "IXPAPXBNIXTX"
    cle_sub = "MTJLIENAPUWQHGFCVZDBOSYKXR"
    motcle = "CHEVAL"
    etape1 = transposition_dechiffrer(message, motcle)   # retire couche 3
    etape2 = substitution_dechiffrer(etape1, cle_sub)    # retire couche 2
    print("Apres transposition :", etape1)
    print("Apres substitution  :", etape2)
    for k, texte in cesar_force_brute(etape2):           # retire couche 1
        print(f"k={k:2d} : {texte}")


# ---------- Interface terminal ----------
import io
from contextlib import redirect_stdout


def capturer(fonction):
    """Execute une fonction qui affiche du texte et renvoie ce texte."""
    tampon = io.StringIO()
    with redirect_stdout(tampon):
        fonction()
    return tampon.getvalue().rstrip()


def lire(prompt):
    return input(prompt).strip().upper().replace(" ", "")


def lire_entier(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Entrez un nombre entier.")


def afficher_resultat(texte):
    """Affiche le resultat (il reste a l'ecran), attend que l'on tape 0."""
    print()
    print(texte)
    print()
    while input("Tapez 0 pour continuer : ").strip() != "0":
        pass


MENU = (
    "=== CryptoBox - brique 1 ===\n"
    "1. Cesar : chiffrer\n"
    "2. Cesar : dechiffrer\n"
    "3. Cesar : force brute (25 cles)\n"
    "4. Substitution : chiffrer\n"
    "5. Substitution : dechiffrer\n"
    "6. Transposition : chiffrer\n"
    "7. Transposition : dechiffrer\n"
    "8. Lancer les tests\n"
    "9. Solve challenge\n"
    "0. Quitter\n"
)


def menu():
    while True:
        print()
        print(MENU)
        choix = input("Choix : ").strip()
        if choix == "0":
            break
        try:
            if choix == "1":
                sortie = "Resultat : " + cesar_chiffrer(lire("Message : "), lire_entier("Cle k : "))
            elif choix == "2":
                sortie = "Resultat : " + cesar_dechiffrer(lire("Chiffre : "), lire_entier("Cle k : "))
            elif choix == "3":
                essais = cesar_force_brute(lire("Chiffre : "))
                sortie = "\n".join(f"k={k:2d} : {t}" for k, t in essais)
            elif choix == "4":
                sortie = "Resultat : " + substitution_chiffrer(lire("Message : "), lire("Cle (26 lettres) : "))
            elif choix == "5":
                sortie = "Resultat : " + substitution_dechiffrer(lire("Chiffre : "), lire("Cle (26 lettres) : "))
            elif choix == "6":
                sortie = "Resultat : " + transposition_chiffrer(lire("Message : "), lire("Mot-cle : "))
            elif choix == "7":
                sortie = "Resultat : " + transposition_dechiffrer(lire("Chiffre : "), lire("Mot-cle : "))
            elif choix == "8":
                sortie = capturer(tests)
            elif choix == "9":
                sortie = capturer(challenge)
            else:
                sortie = "Choix invalide."
        except ValueError as e:
            sortie = "Erreur : " + str(e)
        afficher_resultat(sortie)


if __name__ == "__main__":
    menu()