"""CryptoBox - brique 3 (TP3) : RSA jouet et empreintes SHA-256.

Ce fichier reutilise les briques precedentes (dossiers tp1 et tp2) et les modules
rsa.py et empreintes.py (dossier tp3)."""

import os
import sys

# Racine du depot : permet d'importer les dossiers tp1 et tp2 depuis tp3
DOSSIER_TP3 = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(DOSSIER_TP3))

# --- Brique 1 (dossier tp1) ---
from tp1.index import (
    cesar_chiffrer,
    cesar_dechiffrer,
    cesar_force_brute,
    substitution_chiffrer,
    substitution_dechiffrer,
    transposition_chiffrer,
    transposition_dechiffrer,
    tests as tests_tp1,
    capturer,
    lire,
    lire_entier,
    afficher_resultat,
)

# --- Brique 2 (dossier tp2) ---
from tp2.vigenere import vigenere_chiffrer, vigenere_dechiffrer, tests_vigenere

# --- Brique 3 (dossier tp3) ---
from rsa import (
    fabriquer_cles,
    chiffrer_mot,
    dechiffrer_mot,
    casser_rsa,
    tests_rsa,
)
from empreintes import (
    sha256_texte,
    sha256_fichier,
    comparer_fichiers,
    retrouver_mot_de_passe,
    tests_empreintes,
)

# ---------- Donnees du challenge (sujet du groupe 2) ----------
RSA_PRIVE_N, RSA_PRIVE_D = 11651, 3353
RSA_MESSAGE = [479, 9015, 9176, 8247, 479, 8247, 2911, 9245]
CASSE_N, CASSE_E = 11573, 17
CASSE_MESSAGE = [590, 7574, 2351, 2351, 3498, 2351, 7056, 5290]
EMPREINTE_BONUS = "0b2c0387674bd3cb97bcd376050d732be8a82c7a8ecfad175b79791a8d6e7556"


# ---------- Outils de saisie ----------
def lire_nombres(prompt):
    """Lit une suite de nombres separes par des espaces ou des virgules."""
    texte = input(prompt).replace(",", " ")
    try:
        return [int(x) for x in texte.split()]
    except ValueError:
        raise ValueError("Entrez uniquement des nombres entiers separes par des espaces.")


def lire_vigenere(prompt):
    return input(prompt)


# ---------- Tests ----------
def tests():
    tests_tp1()
    tests_vigenere()
    tests_rsa()
    tests_empreintes()
    print("Tous les tests passent.")


# ---------- Challenge TP3 ----------
def solve_challenge():
    lignes = []

    # 1) Flag RSA : cle privee (n, d) donnee
    mot1 = dechiffrer_mot(RSA_MESSAGE, RSA_PRIVE_D, RSA_PRIVE_N)
    lignes.append(f"Question 1 - Flag RSA (n = {RSA_PRIVE_N}, d = {RSA_PRIVE_D})")
    lignes.append("   " + " ".join(map(str, RSA_MESSAGE)) + " -> " + mot1)

    # 2) Flag casse RSA : cle publique seulement
    p, q, phi, d = casser_rsa(CASSE_N, CASSE_E)
    mot2 = dechiffrer_mot(CASSE_MESSAGE, d, CASSE_N)
    lignes.append("")
    lignes.append(f"Question 2 - Flag casse RSA (n = {CASSE_N}, e = {CASSE_E})")
    lignes.append(f"   p = {p}, q = {q}, phi = {phi}, d = {d}")
    lignes.append("   " + " ".join(map(str, CASSE_MESSAGE)) + " -> " + mot2)

    # 3) Bonus : mot de passe de 4 lettres
    mdp = retrouver_mot_de_passe(EMPREINTE_BONUS)
    lignes.append("")
    lignes.append("Bonus - mot de passe (4 lettres, AAAA a ZZZZ)")
    lignes.append("   " + (mdp if mdp else "non trouve"))
    return "\n".join(lignes)


# ---------- Menu ----------
MENU = (
    "=== CryptoBox - brique 3 (TP3) ===\n"
    "-- Briques precedentes --\n"
    "1. Cesar : chiffrer\n"
    "2. Cesar : dechiffrer\n"
    "3. Cesar : force brute (25 cles)\n"
    "4. Substitution : chiffrer\n"
    "5. Substitution : dechiffrer\n"
    "6. Transposition : chiffrer\n"
    "7. Transposition : dechiffrer\n"
    "8. Vigenere : chiffrer\n"
    "9. Vigenere : dechiffrer\n"
    "-- RSA jouet --\n"
    "10. RSA : fabriquer les cles (p, q, e)\n"
    "11. RSA : chiffrer un mot\n"
    "12. RSA : dechiffrer un mot\n"
    "13. RSA : casser une cle publique (n, e)\n"
    "-- Empreintes SHA-256 --\n"
    "14. SHA-256 d'un texte\n"
    "15. SHA-256 d'un fichier\n"
    "16. Comparer deux fichiers\n"
    "17. Retrouver un mot de passe de 4 lettres\n"
    "-- Autres --\n"
    "18. Lancer les tests\n"
    "19. Solve challenge\n"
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
                sortie = vigenere_chiffrer(lire_vigenere("Message : "), lire("Cle : "))
            elif choix == "9":
                sortie = vigenere_dechiffrer(lire_vigenere("Texte chiffre : "), lire("Cle : "))
            elif choix == "10":
                p, q, e = lire_entier("p : "), lire_entier("q : "), lire_entier("e : ")
                n, phi, d = fabriquer_cles(p, q, e)
                sortie = (f"n = p x q = {n}\nphi = (p-1) x (q-1) = {phi}\nd = {d}\n"
                          f"Cle publique : (n = {n}, e = {e})\nCle privee   : (n = {n}, d = {d})")
            elif choix == "11":
                mot = lire("Mot (A-Z) : ")
                nombres = chiffrer_mot(mot, lire_entier("e : "), lire_entier("n : "))
                sortie = "Resultat : " + " ".join(map(str, nombres))
            elif choix == "12":
                nombres = lire_nombres("Nombres chiffres (separes par des espaces) : ")
                sortie = "Resultat : " + dechiffrer_mot(nombres, lire_entier("d : "), lire_entier("n : "))
            elif choix == "13":
                n, e = lire_entier("n : "), lire_entier("e : ")
                p, q, phi, d = casser_rsa(n, e)
                sortie = f"p = {p}\nq = {q}\nphi = {phi}\nd = {d}"
                if input("Dechiffrer un message ? (o/n) : ").strip().lower() == "o":
                    nombres = lire_nombres("Nombres chiffres : ")
                    sortie += "\nMot : " + dechiffrer_mot(nombres, d, n)
            elif choix == "14":
                sortie = "SHA-256 : " + sha256_texte(input("Texte : "))
            elif choix == "15":
                sortie = "SHA-256 : " + sha256_fichier(input("Chemin du fichier : ").strip())
            elif choix == "16":
                f1 = input("Fichier 1 : ").strip()
                f2 = input("Fichier 2 : ").strip()
                identiques, h1, h2 = comparer_fichiers(f1, f2)
                verdict = "IDENTIQUES" if identiques else "MODIFIES (empreintes differentes)"
                sortie = f"{f1} : {h1}\n{f2} : {h2}\nFichiers {verdict}"
            elif choix == "17":
                mdp = retrouver_mot_de_passe(input("Empreinte SHA-256 : "))
                sortie = "Mot de passe : " + mdp if mdp else "Aucun mot de passe de 4 lettres ne correspond."
            elif choix == "18":
                sortie = capturer(tests)
            elif choix == "19":
                sortie = solve_challenge()
            else:
                sortie = "Choix invalide."
        except ValueError as e:
            sortie = "Erreur : " + str(e)
        afficher_resultat(sortie)


if __name__ == "__main__":
    menu()
