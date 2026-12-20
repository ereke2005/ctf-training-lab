# crypto-03 · Vigenère trahi

**Catégorie / Category:** Crypto · **Difficulté / Difficulty:** ★★☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Un message a été chiffré avec Vigenère (clé inconnue, répétée). On sait que tout flag commence par `FLAG`.

### Fichiers
- `message.txt` : `HEFI{EJ_OHY_EEJ_EXXV_EF_EEJ}`
- `solve.py` : script de solution

### Solution
Vigenère chiffre chaque lettre avec `C_i = (P_i + K_i) mod 26`. En connaissant le clair (`FLAG`) et le chiffré, on retrouve directement les lettres de la clé : `K_i = (C_i - P_i) mod 26`.

1. `H-F`, `E-L`, `F-A`, `I-G` → fragment de clé `CTFC`.
2. Le `C` qui revient en position 1 et 4 montre que la clé a une période de 3 : la clé est `CTF`.
3. On déchiffre tout le message avec cette clé.

```text
Clé     : CTF
Message : FLAG{LE_MOT_CLE_CEST_LA_CLE}
```

### Ce qu'il faut retenir
Un chiffrement par substitution polyalphabétique comme Vigenère tombe dès qu'un fragment de clair est connu (attaque par mot probable / crib). Une clé courte et réutilisée est le point faible : plus la clé est courte par rapport au message, plus l'attaque est facile.

---

## 🇬🇧 English

### Challenge
A message was encrypted with Vigenère (unknown, repeating key). Every flag starts with `FLAG`.

### Files
- `message.txt`: `HEFI{EJ_OHY_EEJ_EXXV_EF_EEJ}`
- `solve.py`: solution script

### Solution
Vigenère encrypts each letter as `C_i = (P_i + K_i) mod 26`. Knowing the plaintext (`FLAG`) and ciphertext directly gives key letters: `K_i = (C_i - P_i) mod 26`. The repeating pattern reveals a period-3 key: `CTF`. Decrypt the whole message with it.

### Takeaway
A polyalphabetic cipher like Vigenère falls as soon as a plaintext fragment is known (known-plaintext / crib attack). A short, reused key is the weak point: the shorter the key relative to the message, the easier the attack.
