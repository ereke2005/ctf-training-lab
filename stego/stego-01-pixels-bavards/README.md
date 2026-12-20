# stego-01 · Pixels bavards

**Catégorie / Category:** Stégano · **Difficulté / Difficulty:** ★★☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Cette image semble banale : un dégradé coloré. Elle cache pourtant un message.

### Fichiers
- `image.png` : l'image (200×120)
- `solve.py` : script de solution

### Solution
1. Une image PNG est sans perte : modifier le bit de poids faible (LSB) d'un canal change la couleur d'une unité sur 255, invisible à l'œil.
2. On lit le LSB du canal rouge pixel par pixel (ligne par ligne), on regroupe les bits par 8 pour former des octets.
3. On s'arrête au premier octet nul (terminateur).

```text
Message caché : FLAG{le_lsb_cache_tout}
```

Autres pistes à tester sur un challenge réel : LSB des canaux vert/bleu, ordre des pixels différent, outils `zsteg`, `exiftool`, `binwalk`, `strings`.

### Ce qu'il faut retenir
La stéganographie cache l'existence du message, pas son contenu : sans chiffrement, quiconque connaît la méthode le lit. Pour résister, combine-la avec un vrai chiffrement.

---

## 🇬🇧 English

### Challenge
This image looks harmless: a colored gradient. It hides a message.

### Files
- `image.png`: the image (200×120)
- `solve.py`: solution script

### Solution
1. PNG is lossless: flipping the least significant bit (LSB) of a channel changes a color by at most 1/255, invisible to the eye.
2. Read the red channel's LSB pixel by pixel (row by row), group bits by 8 into bytes.
3. Stop at the first null byte (terminator).

Other leads on a real challenge: green/blue channel LSB, different pixel order, tools `zsteg`, `exiftool`, `binwalk`, `strings`.

### Takeaway
Steganography hides that a message exists, not its content: without encryption, anyone who knows the method can read it. Combine it with real encryption.
