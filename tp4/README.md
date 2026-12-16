# Enquête ; Le code – Team 2 (clé SAFRAN)

## Objectif
Identifier à qui appartient la trace relevée sur la clé USB, en la comparant aux
5 empreintes de mon carnet, puis déchiffrer le message volé (Vigenère) avec la
clé du coupable.

## Méthode
1. Chargement des images en niveaux de gris (`cv2.imread(fichier, 0)`).
2. Score de chaque empreinte contre le centre de la trace : redimensionnement x0,5,
   rotations de -60° à +60° (pas de 3°), `matchTemplate` en `TM_CCOEFF_NORMED`,
   meilleur résultat retenu.
3. Seuil : 0,60. Au-dessus, la personne possède ce doigt ; sinon, personne.
4. Déchiffrement Vigenère avec la clé de la team identifiée (seules les lettres
   avancent dans la clé ; espaces, virgules, points et retours à la ligne sont ignorés).

## Tableau des scores (seuil utilisé : 0,60)

| Team | Clé | Score | > 0,60 ? |
|---|---|---|---|
| Team 19 | ORANGER | 0.302 | non |
| Team 30 | JASMIN | 0.266 | non |
| Team 45 | MELEZE | 0.254 | non |
| Team 2 (nous) | SAFRAN | 0.216 | non |
| Team 7 | NOISETTE | 0.209 | non |

Vérification du programme : l'auto-comparaison de chaque empreinte avec elle-même
donne 1.000, donc la fonction de score est correcte.

## Le piège rencontré : le faux doigt
Aucun score ne dépasse 0,60 (meilleur : 0.302) et aucun ne se détache nettement
des autres (0.21 à 0.30). La trace n'appartient donc à personne de mon carnet.

Contrôle croisé avec le message chiffré :
- Les 5 clés du carnet (SAFRAN, ORANGER, JASMIN, MELEZE, NOISETTE) donnent du
  texte illisible.
- En utilisant le texte connu « LE CODE EST » en fin de phrase, j'ai retrouvé la
  clé **PEUPLIER**, qui n'appartient à aucune team de mon carnet. Elle déchiffre :
  « SI VOUS LISEZ CECI, VOTRE CODE DE COMPARAISON MARCHE. LE VRAI SUJET, NON.
  LE CODE EST KIWI. » : c'est un leurre. Le vrai coupable n'est pas dans mon carnet.

Pas de faux jumeau ici : aucune empreinte ne ressemble fortement à la trace.

## Réponse à « Enquête ; Le code »
**INCONNU**

## Bonus
Non applicable : il n'y a pas de coupable parmi mes 5 empreintes, donc pas
d'empreinte à annoter.

## Lancer le programme
```bash
pip install opencv-python
python3 tp4/index.py
```