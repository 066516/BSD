"""
Enquête ; Le code - Team 2
Compare la trace de la clé USB à toutes les empreintes listées dans empreintes.csv.
Si un score depasse le seuil -> dechiffre le message Vigenère avec la clé du coupable.
Sinon -> faux doigt -> INCONNU.
"""
import csv
import os
import cv2

BASE = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.join(BASE, "image")
SEUIL = 0.60
TRACE = "ndzkuwhz.png"

MESSAGE = """HM PDFA PZHIT RPKM, MDXLT NWHV SI
WDXXEIPMMDY UEIRLY. AP DVRX WOYPB, RFC. PY
RZLI VHX EXHQ."""


def charger(nom):
    chemin = os.path.join(DOSSIER, nom)
    img = cv2.imread(chemin, 0)
    if img is None:
        raise FileNotFoundError(f"Image introuvable : {chemin}")
    return img


def score(trace, empreinte):
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur = -1
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h // 4:3 * h // 4, w // 4:3 * w // 4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        meilleur = max(meilleur, res.max())
    return float(meilleur)


def vigenere_dechiffre(texte, cle):
    out, i = [], 0
    for c in texte:
        if c.isalpha():
            out.append(chr((ord(c) - ord(cle[i % len(cle)])) % 26 + 65))
            i += 1
        else:
            out.append(c)
    return "".join(out)


def lire_csv():
    """Lit empreintes.csv. Un meme doublon (meme team + meme cle) est ignore."""
    vus, lignes = set(), []
    with open(os.path.join(BASE, "empreintes.csv"), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cle_unique = (row["team"].strip(), row["cle"].strip().upper())
            if cle_unique in vus:
                continue
            vus.add(cle_unique)
            lignes.append({
                "team": row["team"].strip(),
                "cle": row["cle"].strip().upper(),
                "fichier": row["fichier"].strip(),
            })
    return lignes


if __name__ == "__main__":
    trace = charger(TRACE)
    resultats = []
    for l in lire_csv():
        try:
            s = score(trace, charger(l["fichier"]))
        except FileNotFoundError as e:
            print("ATTENTION :", e)
            continue
        resultats.append((s, l))

    resultats.sort(key=lambda x: -x[0])

    print(f"Scores ({len(resultats)} empreintes, seuil {SEUIL}) :")
    for s, l in resultats:
        marque = "  <-- au-dessus du seuil" if s > SEUIL else ""
        print(f"  Team {l['team']:>3} ({l['cle']:9s}) {s:.3f}{marque}")

    meilleur, coupable = resultats[0]
    if meilleur <= SEUIL:
        print(f"\nAucun score > {SEUIL} : faux doigt. Reponse : INCONNU")
    else:
        print(f"\nCoupable probable : Team {coupable['team']} ({coupable['cle']}) - {meilleur:.3f}")
        # faux jumeau : un autre score proche mais plus bas
        if len(resultats) > 1:
            s2, l2 = resultats[1]
            if s2 > 0.4:
                print(f"Faux jumeau possible : Team {l2['team']} ({l2['cle']}) - {s2:.3f}")
        texte = vigenere_dechiffre(MESSAGE, coupable["cle"]).replace("\n", " ")
        print("Message dechiffre :", texte)

    # Controle croise : quelle cle du CSV donne un message lisible ?
    print("\nEssai de toutes les cles du CSV :")
    for l in lire_csv():
        t = vigenere_dechiffre(MESSAGE, l["cle"]).replace("\n", " ")
        if "LE CODE EST" in t:
            print(f"  CLE VALIDE : {l['cle']} (Team {l['team']}) -> {t}")