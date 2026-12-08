"""TP3 - Module RSA jouet pour CryptoBox (fichier isole).
RSA code a la main : pas de bibliotheque RSA, pas de pow(m, e, n).
Convention : A = 0, B = 1 ... Z = 25. Chaque lettre est chiffree seule."""

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ---------- Fabrication des cles ----------
def verifier_e(e, phi):
    """Aucun nombre de 2 a e ne doit diviser a la fois e et phi."""
    for k in range(2, e + 1):
        if e % k == 0 and phi % k == 0:
            return False
    return True


def trouver_d(e, phi):
    """Essaie d = 1, 2, 3... jusqu'a (e * d) mod phi = 1."""
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    raise ValueError("Aucun d trouve : e n'est pas valide pour ce phi.")


def fabriquer_cles(p, q, e):
    """Retourne (n, phi, d) a partir de p, q et e."""
    if p < 2 or q < 2:
        raise ValueError("p et q doivent etre des nombres premiers (>= 2).")
    n = p * q
    phi = (p - 1) * (q - 1)
    if n <= 25:
        raise ValueError("Il faut n > 25 pour chiffrer les lettres A a Z.")
    if not verifier_e(e, phi):
        raise ValueError("e n'est pas valide : il partage un diviseur avec phi.")
    d = trouver_d(e, phi)
    return n, phi, d


# ---------- Puissance modulaire ----------
def puissance_mod(m, e, n):
    """Calcule (m ** e) mod n : r = 1, puis e fois r = (r * m) mod n."""
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


# ---------- Chiffrer / dechiffrer un nombre ----------
def chiffrer_nombre(m, e, n):
    if not 0 <= m < n:
        raise ValueError("Le message doit verifier 0 <= m < n.")
    return puissance_mod(m, e, n)


def dechiffrer_nombre(c, d, n):
    if not 0 <= c < n:
        raise ValueError("Le chiffre doit verifier 0 <= c < n.")
    return puissance_mod(c, d, n)


# ---------- Mots : une lettre = un nombre ----------
def chiffrer_mot(mot, e, n):
    """Retourne la liste des nombres chiffres (un par lettre)."""
    if n <= 25:
        raise ValueError("Il faut n > 25.")
    if not mot or not all(c in ALPHA for c in mot):
        raise ValueError("Le mot doit contenir uniquement des lettres A-Z majuscules.")
    return [chiffrer_nombre(ALPHA.index(c), e, n) for c in mot]


def dechiffrer_mot(nombres, d, n):
    """Retourne le mot obtenu en dechiffrant chaque nombre."""
    if n <= 25:
        raise ValueError("Il faut n > 25.")
    lettres = []
    for c in nombres:
        m = dechiffrer_nombre(c, d, n)
        if m > 25:
            raise ValueError(f"Le nombre dechiffre {m} n'est pas une lettre (0 a 25) : mauvaise cle ?")
        lettres.append(ALPHA[m])
    return "".join(lettres)


# ---------- Casse RSA ----------
def casser_rsa(n, e):
    """A partir de la cle publique (n, e) : trouve p et q en essayant les
    diviseurs de n (2, 3, 4...), puis calcule phi et d. Retourne (p, q, phi, d)."""
    p = 2
    while p * p <= n:
        if n % p == 0:
            q = n // p
            phi = (p - 1) * (q - 1)
            if not verifier_e(e, phi):
                raise ValueError("e n'est pas valide pour ce phi.")
            return p, q, phi, trouver_d(e, phi)
        p += 1
    raise ValueError("Aucun diviseur trouve : n est premier ?")


# ---------- Tests ----------
def tests_rsa():
    assert fabriquer_cles(5, 11, 3) == (55, 40, 27)
    assert chiffrer_nombre(9, 3, 55) == 14
    assert dechiffrer_nombre(14, 27, 55) == 9
    assert chiffrer_mot("BSD", 3, 55) == [1, 2, 27]
    assert dechiffrer_mot([1, 2, 27], 27, 55) == "BSD"
    n, phi, d = fabriquer_cles(61, 53, 17)
    assert (n, d) == (3233, 2753)
    assert chiffrer_nombre(65, 17, 3233) == 2790
    assert casser_rsa(55, 3)[:2] == (5, 11)
    print("Tests RSA : OK")


if __name__ == "__main__":
    tests_rsa()
