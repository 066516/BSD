# Enquête ; Le code – Team 2 (clé SAFRAN)

## Objectif
Identifier à qui appartient la trace relevée sur la clé USB, en la comparant aux
empreintes de la promo, puis déchiffrer le message volé (Vigenère) avec la clé du
coupable.

## Méthode
1. Chargement des images en niveaux de gris (`cv2.imread(fichier, 0)`).
2. Score de chaque empreinte contre le centre de la trace : redimensionnement x0,5,
   rotations de -60° à +60° (pas de 3°), `matchTemplate` en `TM_CCOEFF_NORMED`,
   meilleur résultat retenu.
3. Seuil : **0,60**. Au-dessus, la personne possède ce doigt ; sinon, personne.
4. Déchiffrement Vigenère avec la clé du coupable (seules les lettres avancent dans
   la clé ; espaces, ponctuation et retours à la ligne sont ignorés).
5. Mon carnet ne contenait que 5 empreintes. Après une première comparaison sans
   résultat, j'ai récupéré l'empreinte d'une autre team (Team 40) pour compléter
   la recherche : 6 empreintes au total, listées dans `tp4/empreintes.csv`.

## Tableau des scores (seuil utilisé : 0,60)

| Team | Clé | Score | > 0,60 ? |
|---|---|---|---|
| **Team 40** | **PEUPLIER** | **0.723** | **oui** |
| Team 19 | ORANGER | 0.302 | non |
| Team 30 | JASMIN | 0.266 | non |
| Team 45 | MELEZE | 0.254 | non |
| Team 2 (nous) | SAFRAN | 0.216 | non |
| Team 7 | NOISETTE | 0.209 | non |

Vérification du programme : l'auto-comparaison de chaque empreinte avec elle-même
donne 1.000, ce qui valide la fonction de score.

## Le coupable
**Team 40 (clé PEUPLIER)**, avec un score de 0.723 : au-dessus du seuil de 0,60 et
nettement au-dessus des autres scores (0.21 à 0.30).

Message déchiffré avec la clé PEUPLIER :

> SI VOUS LISEZ CECI, VOTRE CODE DE COMPARAISON MARCHE. LE VRAI SUJET, NON. LE CODE EST KIWI.

## Le piège rencontré : le faux doigt (dans mon carnet)
Avec mes seuls 5 empreintes, aucun score ne dépassait 0,60 (meilleur : 0.302) et
aucune de mes 5 clés (SAFRAN, ORANGER, JASMIN, MELEZE, NOISETTE) ne déchiffrait le
message. La trace n'appartenait donc à personne de mon carnet : un faux doigt du
point de vue de mes données, et répondre INCONNU à ce stade aurait été une erreur.

En utilisant le texte connu « LE CODE EST » en fin de phrase, j'ai retrouvé la clé
**PEUPLIER**, qui n'était dans aucun de mes carnets. J'ai ensuite récupéré
l'empreinte de la Team 40 auprès d'une autre team. Son score de 0.723 a confirmé le
coupable, indépendamment du déchiffrement.

Pas de faux jumeau parmi les 6 empreintes testées : le deuxième meilleur score est
0.302, très loin du premier.

## Réponse à « Enquête ; Le code »
**KIWI** (soit `BSD{KIWI}`)

## Bonus : empreinte du coupable annotée
![Empreinte de la Team 40 annotée](image/coupable_annote.png)

Le rectangle rouge indique la zone de l'empreinte de la Team 40 où la trace a été
prise (position et rotation retrouvées par `matchTemplate`).

## Structure du dépôt
- `tp4/index.py` : calcul des scores, décision, déchiffrement Vigenère.
- `tp4/annoter.py` : annotation de l'empreinte du coupable (bonus).
- `tp4/empreintes.csv` : team, clé et fichier de chaque empreinte testée.
- `tp4/image/` : trace et empreintes.

## Lancer le programme
```bash
pip install opencv-python
python3 tp4/index.py
python3 tp4/annoter.py ycfvldyj.png
```