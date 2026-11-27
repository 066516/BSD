# TP2 - CryptoBox, brique 2 : Vigenère

This TP adds Vigenère encryption/decryption (part A) and a Vigenère breaker (part B) to CryptoBox. Everything is coded by hand, without any cryptography library.

## 1. How to launch the tool

Requirements: Python 3 (standard library only).

Folder layout (the `tp2` code imports the `tp1` code, so keep the repo structure):

```
tp1/
  index.py          TP1 code (Caesar, substitution, transposition)
  README.md
tp2/
  index.py          TP2 menu (imports tp1/index.py and vigenere.py)
  vigenere.py       TP2 module: Vigenère, breaker, tests
  data/
    texte_casseur.txt   ciphertext of question 2
    texte_bonus.txt     ciphertext of the bonus
  README.md         this file
```

Launch from the repo root or from the `tp2` folder:

```
python3 tp2/index.py
```

or

```
cd tp2
python3 index.py
```

A menu is shown. Type the number of an option and answer the questions. After each result, type `0` to go back to the menu.

| Option | Action |
|--------|--------|
| 1-7 | TP1 options (Caesar, substitution, transposition), imported from `tp1` |
| 8 | Run the tests (TP1 and Vigenère) |
| 9 | Vigenère: encrypt |
| 10 | Vigenère: decrypt |
| 11 | Vigenère breaker (key length known) |
| 12 | Vigenère breaker (key length unknown, tries L = 2 to 10) |
| 13 | Solve challenge (the three questions of the subject) |
| 0 | Quit |

For options 9 to 12, paste the text (it can have several lines) and finish with an empty line, or type `@path/to/file.txt` to load a file, for example `@data/texte_casseur.txt`.

To run only the Vigenère tests: `python3 vigenere.py` (inside `tp2`).

## 2. How the algorithms are coded

### Reuse of TP1

`tp2/index.py` adds the repo root to `sys.path`, then does `from tp1.index import ...` to reuse the TP1 functions (ciphers, input helpers, display helper). Nothing from TP1 is copied.

### Vigenère: `vigenere_chiffrer` and `vigenere_dechiffrer` (`vigenere.py`)

Both call one function, `_vigenere(texte, cle, sens)`: `sens = +1` encrypts and `sens = -1` decrypts.

- `normaliser` puts the text in uppercase and removes accents.
- A counter `i` counts the letters already processed. The key letter used is `cle[i % len(cle)]`.
- Spaces, digits and punctuation are copied as they are, and the counter does not move on them.

### Breaker: `casseur_vigenere(texte, longueur)`

1. Keep only the letters of the ciphertext.
2. Cut them into L columns (`lettres[j::longueur]` is column j).
3. In each column, find the most frequent letter with `max(ALPHA, key=colonne.count)`.
4. Shift = (that letter - E) mod 26. The key letter is the letter of that rank.
5. Join the L key letters.

### Unknown length: `casseur_longueur_inconnue` and `longueur_probable`

`casseur_longueur_inconnue` runs the breaker for L = 2 to 10 and returns the key and the decrypted text for each L. `longueur_probable` keeps the smallest L whose text is readable. `est_lisible` decides this by counting common French words (LE, LA, DE, ET, ...): if they make up at least 12% of the words, the text is considered readable.

## 3. How the algorithms work

### Vigenère

Vigenère is a Caesar cipher whose shift changes at each letter. Each key letter gives a shift (A = 0, B = 1, ... Z = 25), and the key is repeated along the text. To encrypt, add the shift to the letter (mod 26). To decrypt, subtract it.

Example with key `CLE` and the text `ATTAQUE A L'AUBE`:

| Text letter | A | T | T | A | Q | U | E |
|---|---|---|---|---|---|---|---|
| Key letter | C | L | E | C | L | E | C |
| Result | C | E | X | C | B | Y | G |

The key advances only on letters, so the space and the apostrophe are copied and do not use a key letter. Result: `CEXCBYG L P'CFFG`.

### The breaker

With a key of length L, the letters at positions j, j + L, j + 2L, ... were all shifted by the same key letter, so each column is a simple Caesar cipher. In French, the most frequent letter is E, so the most frequent letter of a column is an encrypted E. The distance from E to that letter is the shift, which gives the key letter. It works on any French text that is long enough, because frequency analysis needs enough letters in each column.

### Unknown key length

With a wrong L, each column mixes several shifts, so the result is gibberish. The right length is the smallest L that gives readable text.

## 4. Tests

| Key | Text | Result |
|-----|------|--------|
| CLE | ATTAQUE A L'AUBE | CEXCBYG L P'CFFG |
| TP | LA CLE, 14H | EP VAX, 14W |
