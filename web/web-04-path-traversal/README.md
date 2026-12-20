# web-04 · Path Traversal

**Catégorie / Category:** Web · **Difficulté / Difficulty:** ★☆☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Le site publie des documents dans un dossier `docs`. Un fichier `secret.txt` existe juste à côté, hors de ce dossier. Lis-le.

### Fichiers
- `app.py` : l'application (local uniquement : `python3 app.py`, port 5004)
- `solve.py` : script de solution

### Solution
La route `/docs?file=...` colle le paramètre `file` directement au chemin du dossier `docs`, sans vérifier qu'il reste dedans. `../` permet de remonter d'un niveau.

```text
GET /docs?file=bienvenue.txt      -> contenu public
GET /docs?file=../secret.txt      -> FLAG{un_dossier_sans_verrou_fuit_toujours}
```

### Ce qu'il faut retenir
Ne jamais construire un chemin de fichier à partir d'une entrée utilisateur sans le normaliser et vérifier qu'il reste dans le dossier autorisé (par exemple avec `os.path.realpath` puis une vérification de préfixe, ou une liste blanche de noms de fichiers).

---

## 🇬🇧 English

### Challenge
The site serves documents from a `docs` folder. A `secret.txt` file sits right next to it, outside that folder. Read it.

### Files
- `app.py`: the app (local only: `python3 app.py`, port 5004)
- `solve.py`: solution script

### Solution
The `/docs?file=...` route concatenates the `file` parameter directly onto the `docs` folder path, without checking it stays inside. `../` walks up one level.

### Takeaway
Never build a file path from user input without normalizing it and checking it stays inside the allowed directory (e.g. `os.path.realpath` plus a prefix check, or a filename allowlist).
