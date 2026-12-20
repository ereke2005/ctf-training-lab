# stego-02 · Chunk PNG bavard

**Catégorie / Category:** Stégano · **Difficulté / Difficulty:** ★☆☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Une image toute simple, un fond bleu uni. Rien à voir dans les pixels... et si le flag n'était pas dans les pixels ?

### Fichiers
- `image.png`
- `solve.py` : script de solution

### Solution
Le format PNG autorise des blocs (« chunks ») de métadonnées texte (`tEXt`), invisibles à l'affichage mais lisibles par tout outil qui sait les lire (Pillow, `exiftool`, `strings`).

```text
build_note = FLAG{les_metadonnees_parlent_trop}
```

### Ce qu'il faut retenir
Les métadonnées d'un fichier (EXIF d'une photo, commentaires PNG, propriétés d'un PDF) voyagent souvent avec le fichier sans que personne n'y pense. Avant de publier un fichier, vérifie ses métadonnées.

---

## 🇬🇧 English

### Challenge
A plain image, solid blue background. Nothing to see in the pixels... what if the flag isn't in the pixels?

### Files
- `image.png`
- `solve.py`: solution script

### Solution
PNG supports text metadata chunks (`tEXt`), invisible on screen but readable by any tool that reads them (Pillow, `exiftool`, `strings`).

### Takeaway
A file's metadata (a photo's EXIF, PNG comments, a PDF's properties) often travels with it unnoticed. Check a file's metadata before publishing it.
