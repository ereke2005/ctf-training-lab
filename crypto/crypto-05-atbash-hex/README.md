# crypto-05 · Atbash + hex

**Catégorie / Category:** Crypto · **Difficulté / Difficulty:** ★☆☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Un message a été transformé deux fois. Retrouve-le.

### Fichiers
- `message.txt` : `554f5a547b7a67797a68735f787668675f687a5f6b696c6b69765f726d65766968767d`
- `solve.py` : script de solution

### Solution
1. Uniquement des caractères `0-9a-f` : c'est de l'hexadécimal. On décode → `UOZT{zgyzhs_xvhg_hz_kilkiv_rmevihv}`.
2. `UOZT{` ressemble à `FLAG{` « inversé » alphabétiquement : chiffre Atbash (A↔Z, B↔Y, C↔X, ...). On applique Atbash (il est son propre inverse).

```text
FLAG{atbash_cest_sa_propre_inverse}
```

### Ce qu'il faut retenir
Atbash est une simple substitution sans clé : entièrement déterministe et cassable instantanément dès qu'on la reconnaît. Combiner plusieurs encodages faibles (hex + Atbash) ne crée pas un chiffrement fort.

---

## 🇬🇧 English

### Challenge
A message was transformed twice. Recover it.

### Files
- `message.txt`: `554f5a547b7a67797a68735f787668675f687a5f6b696c6b69765f726d65766968767d`
- `solve.py`: solution script

### Solution
1. Only `0-9a-f` characters: hexadecimal. Decode it → `UOZT{zgyzhs_xvhg_hz_kilkiv_rmevihv}`.
2. `UOZT{` looks like an alphabet-reversed `FLAG{`: Atbash cipher (A↔Z, B↔Y, C↔X, ...), its own inverse.

### Takeaway
Atbash is a keyless substitution: fully deterministic and instantly broken once recognized. Stacking weak encodings (hex + Atbash) doesn't add real strength.
