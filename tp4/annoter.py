"""
Bonus : annote l'empreinte du coupable pour montrer où la trace a été prise.
Usage : python3 tp4/annoter.py ycfvldyj.png
"""
import os
import sys
import cv2
from index import charger, DOSSIER, TRACE

SEUIL = 0.60


def meilleure_position(trace, empreinte):
    """Même calcul que score(), mais renvoie aussi l'angle et la position."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    best = (-1, 0, (0, 0), (0, 0))
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h // 4:3 * h // 4, w // 4:3 * w // 4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, mx, _, loc = cv2.minMaxLoc(res)
        if mx > best[0]:
            best = (mx, angle, loc, (centre.shape[1], centre.shape[0]))
    return best


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage : python3 tp4/annoter.py nom_du_fichier.png")

    fichier = sys.argv[1]
    trace = charger(TRACE)
    empreinte = charger(fichier)

    sc, angle, (x, y), (tw, th) = meilleure_position(trace, empreinte)
    if sc <= SEUIL:
        sys.exit(f"Score {sc:.3f} <= {SEUIL} : pas de coupable, rien à annoter.")

    # Coordonnées remises à l'échelle d'origine (on avait réduit x0,5)
    x, y, tw, th = x * 2, y * 2, tw * 2, th * 2
    img = cv2.cvtColor(empreinte, cv2.COLOR_GRAY2BGR)
    cv2.rectangle(img, (x, y), (x + tw, y + th), (0, 0, 255), 3)
    cv2.putText(img, f"Trace USB (score {sc:.2f}, rot. {angle} deg)",
                (x, max(y - 10, 20)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    sortie = os.path.join(DOSSIER, "coupable_annote.png")
    cv2.imwrite(sortie, img)
    print("Image sauvegardée :", sortie)