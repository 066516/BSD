"""CryptoBox - brique 2 (TP2) : Vigenere (chiffrer, dechiffrer, casseur).

Ce fichier reutilise la brique 1 (dossier tp1) et le module vigenere.py (dossier tp2).
Aucune bibliotheque de cryptographie."""

import os
import sys

# Racine du depot : permet d'importer le dossier tp1 depuis tp2
DOSSIER_TP2 = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(DOSSIER_TP2)
sys.path.insert(0, RACINE)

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
from vigenere import (
    vigenere_chiffrer,
    vigenere_dechiffrer,
    casseur_vigenere,
    casseur_longueur_inconnue,
    longueur_probable,
    tests_vigenere,
)

DATA = os.path.join(DOSSIER_TP2, "data")


# ---------- Outils de saisie ----------
def lire_fichier(nom):
    with open(os.path.join(DATA, nom), encoding="utf-8") as f:
        return f.read()


def lire_texte_long(prompt):
    """Lit un texte sur plusieurs lignes (ligne vide = fin de saisie).
    On peut aussi taper @chemin/du/fichier.txt pour charger un fichier."""
    print(prompt + " (terminez par une ligne vide, ou tapez @fichier.txt)")
    lignes = []
    while True:
        ligne = input()
        if not lignes and ligne.startswith("@"):
            chemin = ligne[1:].strip()
            try:
                with open(chemin, encoding="utf-8") as f:
                    return f.read()
            except OSError:
                raise ValueError("Fichier introuvable : " + chemin)
        if ligne.strip() == "":
            break
        lignes.append(ligne)
    return "\n".join(lignes)


# ---------- Tests ----------
def tests():
    tests_tp1()
    tests_vigenere()
    print("Tous les tests passent.")


# ---------- Challenge TP2 ----------
def solve_challenge():
    """Resout les trois questions du sujet (groupe 2)."""
    lignes = []

    # 1) Flag Vigenere : message court + cle donnee
    flag1 = vigenere_dechiffrer("TCKEMYLX", "GTKZYO")
    lignes.append("Question 1 - Flag Vigenere (cle GTKZYO)")
    lignes.append("   TCKEMYLX -> " + flag1)

    # 2) Flag casseur : texte long, longueur de cle 9
    texte = lire_fichier("texte_casseur.txt")
    cle = casseur_vigenere(texte, 9)
    clair = vigenere_dechiffrer(texte, cle).replace("\n", " ")
    lignes.append("")
    lignes.append("Question 2 - Flag casseur (longueur de cle 9)")
    lignes.append("   Cle trouvee : " + cle)
    lignes.append("   Debut du texte : " + clair[:60] + "...")

    # 3) Bonus : longueur inconnue
    bonus = lire_fichier("texte_bonus.txt")
    lignes.append("")
    lignes.append("Bonus - longueur inconnue (essais L = 2 a 10)")
    for L, cle_b, texte_b in casseur_longueur_inconnue(bonus):
        debut = texte_b.replace("\n", " ")[:45]
        lignes.append(f"   L={L:2d} cle={cle_b:<10} {debut}")
    resultat = longueur_probable(bonus)
    if resultat:
        L, cle_b, _ = resultat
        lignes.append(f"   Plus petite longueur lisible : L = {L}, cle = {cle_b}")
    return "\n".join(lignes)


# ---------- Menu ----------
MENU = (
    "=== CryptoBox - brique 2 (TP2) ===\n"
    "1. Cesar : chiffrer\n"
    "2. Cesar : dechiffrer\n"
    "3. Cesar : force brute (25 cles)\n"
    "4. Substitution : chiffrer\n"
    "5. Substitution : dechiffrer\n"
    "6. Transposition : chiffrer\n"
    "7. Transposition : dechiffrer\n"
    "8. Lancer les tests\n"
    "9. Vigenere : chiffrer\n"
    "10. Vigenere : dechiffrer\n"
    "11. Casseur Vigenere (longueur de cle connue)\n"
    "12. Casseur Vigenere (longueur inconnue, L = 2 a 10)\n"
    "13. Solve challenge\n"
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
                texte = lire_texte_long("Message")
                sortie = vigenere_chiffrer(texte, lire("Cle : "))
            elif choix == "10":
                texte = lire_texte_long("Texte chiffre")
                sortie = vigenere_dechiffrer(texte, lire("Cle : "))
            elif choix == "11":
                texte = lire_texte_long("Texte chiffre")
                cle = casseur_vigenere(texte, lire_entier("Longueur de la cle : "))
                sortie = "Cle trouvee : " + cle + "\n\n" + vigenere_dechiffrer(texte, cle)
            elif choix == "12":
                texte = lire_texte_long("Texte chiffre")
                lignes = []
                for L, cle, clair in casseur_longueur_inconnue(texte):
                    debut = clair.replace("\n", " ")[:60]
                    lignes.append(f"L={L:2d} cle={cle:<10} {debut}")
                resultat = longueur_probable(texte)
                if resultat:
                    lignes.append(f"\nPlus petite longueur lisible : L = {resultat[0]}, cle = {resultat[1]}")
                sortie = "\n".join(lignes)
            elif choix == "13":
                sortie = solve_challenge()
            else:
                sortie = "Choix invalide."
        except ValueError as e:
            sortie = "Erreur : " + str(e)
        afficher_resultat(sortie)


if __name__ == "__main__":
    menu()
