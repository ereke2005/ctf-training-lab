# stego-04 · Espaces invisibles

**Catégorie / Category:** Stégano · **Difficulté / Difficulty:** ★★☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Un poème, en apparence tout à fait ordinaire. Regarde de plus près la fin de chaque ligne.

### Fichiers
- `poeme.txt`
- `solve.py` : script de solution

### Solution
Chaque ligne se termine soit par une espace normale, soit par une tabulation — invisibles toutes les deux dans un éditeur classique. En lisant le fichier en binaire, on retrouve pour chaque ligne un bit : espace → `0`, tabulation → `1`. En regroupant ces bits par paquets de 8, on reconstitue des octets, donc du texte.

```text
FLAG{les_espaces_en_fin_de_ligne_parlent}
```

### Ce qu'il faut retenir
La stéganographie peut se cacher dans n'importe quel espace « invisible » à l'œil : espaces de fin de ligne, caractères Unicode homoglyphes, largeur nulle (`U+200B`), etc. Un simple `cat -A` ou `od -c` révèle ce qu'un éditeur de texte masque.

---

## 🇬🇧 English

### Challenge
A poem, seemingly perfectly ordinary. Look closer at the end of each line.

### Files
- `poeme.txt`
- `solve.py`: solution script

### Solution
Each line ends with either a plain space or a tab — both invisible in a normal editor. Reading the file in binary mode, each line yields one bit: space → `0`, tab → `1`. Grouping these bits by 8 reconstructs bytes, i.e. text.

### Takeaway
Steganography can hide in any space that's invisible to the eye: trailing whitespace, Unicode homoglyphs, zero-width characters (`U+200B`), etc. A simple `cat -A` or `od -c` reveals what a text editor hides.
