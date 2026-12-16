"""
Enquête ; Le code - Team 2
1) Compare la trace de la clé USB aux 5 empreintes du carnet (OpenCV).
2) Si un score depasse le seuil -> dechiffre le message Vigenère avec la clé du coupable.
3) Sinon -> faux doigt -> reponse INCONNU.
"""
import os
import cv2

DOSSIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "image")
SEUIL = 0.60

TRACE = "ndzkuwhz.png"
EMPREINTES = {
    "Team 2 (SAFRAN)":   "cnujoapa.png",
    "Team 19 (ORANGER)": "rmghhnqa.png",
    "Team 30 (JASMIN)":  "qvcspylq.png",
    "Team 45 (MELEZE)":  "rciesdms.png",
    "Team 7 (NOISETTE)": "veytuvlk.png",
}
CLES = {
    "Team 2 (SAFRAN)":   "SAFRAN",
    "Team 19 (ORANGER)": "ORANGER",
    "Team 30 (JASMIN)":  "JASMIN",
    "Team 45 (MELEZE)":  "MELEZE",
    "Team 7 (NOISETTE)": "NOISETTE",
}
MESSAGE = """HM PDFA PZHIT RPKM, MDXLT NWHV SI
WDXXEIPMMDY UEIRLY. AP DVRX WOYPB, RFC. PY
RZLI VHX EXHQ."""


def charger(nom):
    """Charge une image en niveaux de gris depuis le dossier image/."""
    chemin = os.path.join(DOSSIER, nom)
    img = cv2.imread(chemin, 0)
    if img is None:
        raise FileNotFoundError(f"Image introuvable : {chemin}")
    return img


def score(trace, empreinte):
    """Score de ressemblance (programme fourni par l'enseignant)."""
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
    """Dechiffre Vigenère. Seules les lettres avancent dans la clé."""
    out, i = [], 0
    for c in texte:
        if c.isalpha():
            out.append(chr((ord(c) - ord(cle[i % len(cle)])) % 26 + 65))
            i += 1
        else:
            out.append(c)
    return "".join(out)


if __name__ == "__main__":
    # --- 1. Scores ---
    trace = charger(TRACE)
    scores = {n: score(trace, charger(f)) for n, f in EMPREINTES.items()}

    print("Scores :")
    for n, s in sorted(scores.items(), key=lambda x: -x[1]):
        print(f"  {n:20s} {s:.3f}")

    # --- 2. Decision ---
    coupable, meilleur = max(scores.items(), key=lambda x: x[1])
    if meilleur <= SEUIL:
        print(f"\nAucun score > {SEUIL} : faux doigt. Reponse : INCONNU")
    else:
        texte = vigenere_dechiffre(MESSAGE, CLES[coupable])
        print(f"\nCoupable : {coupable} ({meilleur:.3f})")
        print(texte)

    # --- 3. Verification du programme : auto-comparaison (doit valoir ~1.0) ---
    print("\nVerification (auto-comparaison) :")
    for nom, f in EMPREINTES.items():
        img = charger(f)
        print(f"  {nom}: {score(img, img):.3f}")

    # --- 4. Controle croise : essai des 5 clés sur le message ---
    print("\nEssai des 5 clés du carnet sur le message :")
    for n, k in CLES.items():
        print(f"  {k:9s} -> {vigenere_dechiffre(MESSAGE, k).replace(chr(10), ' ')}")

    # Cle retrouvee par texte connu ("LE CODE EST" en fin de phrase)
    print("\nCle retrouvee par texte connu : PEUPLIER (absente du carnet)")
    print("  ->", vigenere_dechiffre(MESSAGE, "PEUPLIER").replace("\n", " "))