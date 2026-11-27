"""TP2 - Module Vigenere pour CryptoBox (fichier isole).
Chiffrement, dechiffrement et casseur de Vigenere, sans bibliotheque de cryptographie.
Utilise par cryptobox.py : from vigenere import ..."""

import unicodedata

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ---------- Vigenere ----------
def normaliser(texte):
    """Majuscules, accents retires. Espaces, chiffres et ponctuation restent."""
    sortie = []
    for c in unicodedata.normalize("NFD", texte.upper()):
        if not unicodedata.combining(c):
            sortie.append(c)
    return "".join(sortie)


def verifier_cle_vigenere(cle):
    if not cle or not all(c in ALPHA for c in cle):
        raise ValueError("La cle doit contenir uniquement des lettres A-Z.")


def _vigenere(texte, cle, sens):
    """sens = +1 pour chiffrer, -1 pour dechiffrer.
    La cle n'avance que sur les lettres ; le reste est recopie tel quel."""
    verifier_cle_vigenere(cle)
    resultat = []
    i = 0  # nombre de lettres deja traitees = position dans la cle
    for c in normaliser(texte):
        if c in ALPHA:
            decalage = ALPHA.index(cle[i % len(cle)])
            resultat.append(ALPHA[(ALPHA.index(c) + sens * decalage) % 26])
            i += 1
        else:
            resultat.append(c)
    return "".join(resultat)


def vigenere_chiffrer(texte, cle):
    return _vigenere(texte, cle, +1)


def vigenere_dechiffrer(texte, cle):
    return _vigenere(texte, cle, -1)


def casseur_vigenere(texte, longueur):
    """Retrouve la cle (de longueur connue) par analyse de frequences."""
    if longueur < 1:
        raise ValueError("La longueur de la cle doit etre au moins 1.")
    lettres = [c for c in normaliser(texte) if c in ALPHA]
    if len(lettres) < longueur:
        raise ValueError("Texte trop court pour cette longueur de cle.")
    cle = ""
    for j in range(longueur):
        colonne = lettres[j::longueur]                       # colonne j
        frequente = max(ALPHA, key=lambda a: colonne.count(a))  # lettre la plus frequente
        decalage = (ALPHA.index(frequente) - ALPHA.index("E")) % 26
        cle += ALPHA[decalage]
    return cle


def casseur_longueur_inconnue(texte, longueur_max=10):
    """Essaie L = 2 a longueur_max. Retourne une liste de (L, cle, debut du texte)."""
    essais = []
    for L in range(2, longueur_max + 1):
        cle = casseur_vigenere(texte, L)
        essais.append((L, cle, vigenere_dechiffrer(texte, cle)))
    return essais


def est_lisible(texte):
    """Heuristique : un texte francais contient beaucoup de petits mots courants
    (LE, LA, DE, ET, ...). Retourne True si leur proportion est assez elevee."""
    mots_courants = (" LE ", " LA ", " DE ", " ET ", " LES ", " UN ", " DES ", " EN ", " DU ", " QUE ")
    t = " " + texte.replace("\n", " ") + " "
    nb_mots = len(t.split())
    if nb_mots == 0:
        return False
    trouves = sum(t.count(m) for m in mots_courants)
    return trouves / nb_mots >= 0.12


def longueur_probable(texte, longueur_max=10):
    """Retourne (L, cle, texte clair) pour la plus petite longueur qui donne un
    texte lisible, ou None si aucune ne convient."""
    for L, cle, clair in casseur_longueur_inconnue(texte, longueur_max):
        if est_lisible(clair):
            return L, cle, clair
    return None


# ---------- Tests ----------
def tests_vigenere():
    assert vigenere_chiffrer("ATTAQUE A L'AUBE", "CLE") == "CEXCBYG L P'CFFG"
    assert vigenere_chiffrer("LA CLE, 14H", "TP") == "EP VAX, 14W"
    assert vigenere_dechiffrer("EP VAX, 14W", "TP") == "LA CLE, 14H"
    assert est_lisible("LE CHAT DE LA VOISINE ET LE CHIEN DES AMIS SONT EN BAS")
    assert not est_lisible("XQZ PLM RTV KWB ZZQ")
    print("Tests Vigenere : OK")


if __name__ == "__main__":
    tests_vigenere()
