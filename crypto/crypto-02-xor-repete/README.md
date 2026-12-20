# crypto-02 · XOR répété

**Catégorie / Category:** Crypto · **Difficulté / Difficulty:** ★★☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Le flag a été chiffré par XOR avec une clé courte répétée. La clé est inconnue.

### Fichiers
- `cipher.hex` : `2a2d232b1a1a03133d09153d0f130b0e3e061e00050b080c0b1c`
- `solve.py` : script de solution

### Solution
Le XOR est son propre inverse : `chiffré = clair ⊕ clé`, donc `clé = chiffré ⊕ clair`.

1. On connaît le début du clair : un flag commence par `FLAG{` (c'est un *crib*).
2. XOR des 5 premiers octets du chiffré avec `FLAG{` donne `labla`.
3. La clé se répète : `labla` révèle la période 3, donc la clé est `lab`.
4. On déchiffre tout le message avec `lab` répétée.

```text
Clé     : lab
Message : FLAG{xor_et_crib_dragging}
```

### Ce qu'il faut retenir
Un XOR à clé courte répétée est cassé dès qu'on connaît un bout du clair. Un chiffrement sûr demande une clé aussi longue que le message et jamais réutilisée (masque jetable), ou un vrai algorithme comme AES.

---

## 🇬🇧 English

### Challenge
The flag was encrypted with XOR using a short repeating key. The key is unknown.

### Files
- `cipher.hex`: `2a2d232b1a1a03133d09153d0f130b0e3e061e00050b080c0b1c`
- `solve.py`: solution script

### Solution
XOR is its own inverse: `key = ciphertext ⊕ plaintext`.

1. Known plaintext start: a flag begins with `FLAG{` (a *crib*).
2. XOR the first 5 ciphertext bytes with `FLAG{`: you get `labla`.
3. The key repeats: `labla` reveals period 3, so the key is `lab`.
4. Decrypt the whole message with `lab` repeated.

### Takeaway
Repeating-key XOR breaks as soon as a piece of plaintext is known. Safe encryption needs a key as long as the message, never reused (one-time pad), or a real cipher such as AES.
