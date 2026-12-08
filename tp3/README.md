# TP3 - CryptoBox, brique 3 : RSA jouet et empreintes SHA-256

This TP adds two modules to CryptoBox: a toy RSA coded by hand (part A) and SHA-256 fingerprints (part B).

- Part A (`rsa.py`): no RSA library and no ready-made modular power (`pow(m, e, n)` is not used).
- Part B (`empreintes.py`): uses the standard library `hashlib`, as allowed by the subject.

## 1. How to launch the tool

Requirements: Python 3 (standard library only).

Folder layout (`tp3` imports the code of `tp1` and `tp2`, so keep the repo structure):

```
tp1/
  index.py          TP1 code
tp2/
  vigenere.py       TP2 module
tp3/
  index.py          TP3 menu (imports tp1, tp2, rsa.py and empreintes.py)
  rsa.py            TP3 part A: toy RSA, RSA breaker, tests
  empreintes.py     TP3 part B: SHA-256, file comparison, password search, tests
  data/
    exemple_a.txt   two identical files and one modified file,
    exemple_b.txt   to try option 16
    exemple_c.txt
  README.md         this file
```

Launch from the repo root or from the `tp3` folder:

```
python3 tp3/index.py
```

or

```
cd tp3
python3 index.py
```

After each result, type `0` to go back to the menu.

| Option | Action |
|--------|--------|
| 1-9 | Previous modules: Caesar, substitution, transposition (`tp1`) and Vigenère (`tp2`) |
| 10 | RSA: make the keys from p, q and e (gives n, phi, d) |
| 11 | RSA: encrypt a word (one number per letter) |
| 12 | RSA: decrypt a list of numbers |
| 13 | RSA: break a public key (n, e), then optionally decrypt a message |
| 14 | SHA-256 of a text |
| 15 | SHA-256 of a file |
| 16 | Compare two files (identical or modified) |
| 17 | Find a 4-letter password from its SHA-256 fingerprint |
| 18 | Run the tests |
| 19 | Solve challenge (the three questions of the subject) |
| 0 | Quit |

To run the tests of one module only: `python3 rsa.py` or `python3 empreintes.py` (inside `tp3`).

## 2. How the algorithms are coded

### Reuse of previous TPs

`tp3/index.py` adds the repo root to `sys.path`, then imports with `from tp1.index import ...` and `from tp2.vigenere import ...`. Nothing is copied.

### Part A: RSA (`rsa.py`)

| Function | What it does |
|----------|--------------|
| `verifier_e(e, phi)` | Checks that no number from 2 to e divides both e and phi |
| `trouver_d(e, phi)` | Tries d = 1, 2, 3... until `(e * d) % phi == 1` |
| `fabriquer_cles(p, q, e)` | Computes n = p x q, phi = (p-1) x (q-1), checks n > 25 and e, then finds d |
| `puissance_mod(m, e, n)` | `r = 1`, then repeats e times `r = (r * m) % n` |
| `chiffrer_nombre`, `dechiffrer_nombre` | `c = puissance_mod(m, e, n)` and `m = puissance_mod(c, d, n)` |
| `chiffrer_mot`, `dechiffrer_mot` | Apply the above to each letter (A = 0 ... Z = 25), one number per letter |
| `casser_rsa(n, e)` | Tries the divisors 2, 3, 4... of n to find p and q, then computes phi and d |

### Part B: SHA-256 (`empreintes.py`)

| Function | What it does |
|----------|--------------|
| `sha256_texte(texte)` | `hashlib.sha256(texte.encode()).hexdigest()` |
| `sha256_fichier(chemin)` | Reads the file in blocks of 64 KB and feeds them to `hashlib`, so big files work |
| `comparer_fichiers(f1, f2)` | Compares the two fingerprints |
| `retrouver_mot_de_passe(empreinte)` | Tries AAAA, AAAB... ZZZZ and keeps the one with the same fingerprint |

## 3. How the algorithms work

### RSA

RSA uses two keys: a **public** key (n, e) to encrypt and a **private** key (n, d) to decrypt.

1. Choose two prime numbers p and q. Then n = p x q and phi = (p-1) x (q-1).
2. Choose e that shares no divisor with phi.
3. Find d such that (e x d) mod phi = 1.
4. Encrypt a number m: c = m^e mod n. Decrypt: m = c^d mod n.

Example with p = 5, q = 11, e = 3: n = 55, phi = 40, d = 27 (because 3 x 27 = 81 = 2 x 40 + 1). The letter B is 1, and 1^3 mod 55 = 1. The letter S is 18, and 18^3 mod 55 = 5832 mod 55 = 2. The letter D is 3, and 3^3 mod 55 = 27. So `BSD` becomes `1 2 27`.

**Why `puissance_mod` multiplies step by step:** it reduces mod n at each step, so the numbers stay small.

### Breaking toy RSA

The private key d needs phi, and phi needs p and q. The public key gives n = p x q, so if n is small, we can find p by trying the divisors 2, 3, 4... Then phi and d follow. Real RSA uses numbers with hundreds of digits, so this search is impossible; the toy version is breakable only because n is tiny.

### SHA-256

A SHA-256 fingerprint is a 64-character hexadecimal value computed from any data. The same data always gives the same fingerprint, and changing a single character gives a completely different one. This is why it is used to check whether a file was modified (option 16).

### Finding the password

SHA-256 cannot be reversed. Instead, the program computes the fingerprint of every candidate (26^4 = 456,976 words from AAAA to ZZZZ) and keeps the one that matches. This is why short passwords are weak.

## 4. Tests

Each row means: *this operation on this input must give exactly this result.* The tests are checked automatically (option 18).

### RSA

| Operation | Input | Expected result |
|-----------|-------|-----------------|
| Make keys | p = 5, q = 11, e = 3 | n = 55, phi = 40, d = 27 |
| Encrypt a number | 9 (with e = 3, n = 55) | 14 |
| Decrypt a number | 14 (with d = 27, n = 55) | 9 |
| Encrypt a word | `BSD` (with e = 3, n = 55) | `1 2 27` |
| Make keys | p = 61, q = 53, e = 17 | n = 3233, d = 2753 |
| Encrypt a number | 65 (with e = 17, n = 3233) | 2790 |

### SHA-256

| Text | Expected fingerprint |
|------|----------------------|
| `abc` | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` |
| empty text | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `BSD` | `49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93` |

If a result is wrong, Python stops with an `AssertionError`. If everything passes, you see `Tests RSA : OK` and `Tests SHA-256 : OK`.

## 5. Screenshots

### Option 10 — RSA: make keys (`p`, `q`, `e`)

![Option 10 - RSA make keys](screenshots/option_10.png)

### Option 13 — RSA: break a public key (`n`, `e`)

![Option 13 - RSA break public key](screenshots/option_13.png)

### Option 16 — Compare two files (SHA-256)

![Option 16 - Compare two files](screenshots/option_16.png)

### Option 17 — Find a 4-letter password from its SHA-256 fingerprint

![Option 17 - Find 4-letter password](screenshots/option_17.png)

### Option 19 — Solve challenge

![Option 19 - Solve challenge](screenshots/option_19.png)
