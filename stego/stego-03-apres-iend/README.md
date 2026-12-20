# stego-03 · Après IEND

**Catégorie / Category:** Stégano · **Difficulté / Difficulty:** ★☆☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Une image PNG, toujours aussi banale. Le fichier est-il vraiment juste une image ?

### Fichiers
- `image.png`
- `solve.py` : script de solution

### Solution
Un fichier PNG se termine toujours par un chunk `IEND`. Les logiciels d'affichage s'arrêtent de lire à cet endroit, mais rien n'empêche d'ajouter des octets après : ils restent dans le fichier, juste ignorés par les visionneuses.

1. Ouvrir le fichier en binaire.
2. Chercher la signature `IEND` + son CRC (8 octets fixes).
3. Lire tout ce qui suit.

```text
FLAG{les_octets_continuent_apres_iend}
```

### Ce qu'il faut retenir
Beaucoup de formats de fichiers (PNG, JPEG, ZIP...) ont une fin logique identifiable, mais le système de fichiers ne limite pas la taille réelle : un outil comme `binwalk` repère automatiquement ces données « cachées » après la fin déclarée d'un fichier.

---

## 🇬🇧 English

### Challenge
A PNG image, just as plain as the others. Is the file really just an image?

### Files
- `image.png`
- `solve.py`: solution script

### Solution
A PNG file always ends with an `IEND` chunk. Viewers stop reading there, but nothing stops extra bytes from being appended afterward — they stay in the file, just ignored by viewers. Find the `IEND` signature + its CRC, then read everything after it.

### Takeaway
Many file formats (PNG, JPEG, ZIP...) have an identifiable logical end, but the filesystem doesn't cap the real size: a tool like `binwalk` automatically spots this "hidden" data appended after a file's declared end.
