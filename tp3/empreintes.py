"""TP3 - Module empreintes SHA-256 pour CryptoBox (fichier isole).
Utilise la bibliotheque standard hashlib (autorisee pour cette partie)."""

import hashlib
from itertools import product

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def sha256_texte(texte):
    """Empreinte SHA-256 (64 caracteres hexadecimaux) d'un texte."""
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def sha256_fichier(chemin):
    """Empreinte SHA-256 d'un fichier, lu par morceaux (marche pour les gros fichiers)."""
    h = hashlib.sha256()
    try:
        with open(chemin, "rb") as f:
            for bloc in iter(lambda: f.read(65536), b""):
                h.update(bloc)
    except OSError:
        raise ValueError("Fichier introuvable ou illisible : " + chemin)
    return h.hexdigest()


def comparer_fichiers(chemin1, chemin2):
    """Retourne (identiques, empreinte1, empreinte2)."""
    e1 = sha256_fichier(chemin1)
    e2 = sha256_fichier(chemin2)
    return e1 == e2, e1, e2


def retrouver_mot_de_passe(empreinte, longueur=4):
    """Force brute : essaie AAAA, AAAB... jusqu'a ZZZZ et garde le mot de passe
    qui a la meme empreinte. Retourne None s'il n'est pas trouve."""
    empreinte = empreinte.strip().lower()
    for lettres in product(ALPHA, repeat=longueur):
        mot = "".join(lettres)
        if sha256_texte(mot) == empreinte:
            return mot
    return None


# ---------- Tests ----------
def tests_empreintes():
    assert sha256_texte("abc") == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    assert sha256_texte("") == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    assert sha256_texte("BSD") == "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93"
    assert retrouver_mot_de_passe(sha256_texte("AAAC")) == "AAAC"
    print("Tests SHA-256 : OK")


if __name__ == "__main__":
    tests_empreintes()
