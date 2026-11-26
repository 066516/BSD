# CryptoBox

CryptoBox is a Python tool for classical ciphers, built step by step during the course. No cryptography library is used: everything is coded by hand.

## Modules

| TP | Module | Description |
|----|--------|-------------|
| TP1 | Brique 1 | Caesar, substitution and columnar transposition ciphers, with a three-layer challenge |

## Features (TP1)

- **Caesar**: encrypt, decrypt and brute force over the 25 keys
- **Substitution**: encrypt and decrypt with a 26-letter key
- **Transposition**: encrypt and decrypt with a keyword (last row padded with X)
- **Challenge**: removes the three layers one level at a time and shows the flag
- **Tests**: the three examples from the lab sheet

Messages use uppercase letters A to Z only, with no spaces or accents.

## Usage

```
python3 TP1/index.py  
``` 

Choose an option in the menu (1 to 9, or 0 to quit). After each result, type `0` to go back to the menu.
