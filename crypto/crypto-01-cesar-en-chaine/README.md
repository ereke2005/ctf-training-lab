# crypto-01 · César en chaîne

**Catégorie / Category:** Crypto · **Difficulté / Difficulty:** ★☆☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Un message a été transformé deux fois avant d'être envoyé. Retrouve-le.

### Fichiers
- `message.txt` : `TVNITntqbHpoeV91bF96Ym1tcGFfd3Nien0=`
- `solve.py` : script de solution

### Solution
1. Le texte se termine par `=` et n'utilise que des caractères base64 : on décode.
   Résultat : `MSHN{jlzhy_ul_zbmmpa_wsbz}`.
2. Le format `XXXX{...}` ressemble à `FLAG{...}` décalé : c'est un chiffrement de César.
3. Il n'y a que 25 décalages possibles : on les teste tous. Le décalage 7 donne le flag.

```text
décalage  7 : FLAG{cesar_ne_suffit_plus}
```

### Ce qu'il faut retenir
Empiler des encodages faibles ne crée pas de sécurité. L'espace de clés de César (25) se parcourt instantanément. Repère les motifs : `=` final → base64, forme `XXXX{` → flag décalé.

---

## 🇬🇧 English

### Challenge
A message was transformed twice before being sent. Recover it.

### Files
- `message.txt`: `TVNITntqbHpoeV91bF96Ym1tcGFfd3Nien0=`
- `solve.py`: solution script

### Solution
1. Trailing `=` and base64-only characters: decode it. Result: `MSHN{jlzhy_ul_zbmmpa_wsbz}`.
2. The `XXXX{...}` shape looks like a shifted `FLAG{...}`: a Caesar cipher.
3. Only 25 shifts exist: try them all. Shift 7 gives the flag.

### Takeaway
Stacking weak encodings does not add security. Caesar's key space is tiny. Look for patterns: trailing `=` suggests base64; `XXXX{` suggests a shifted flag.
