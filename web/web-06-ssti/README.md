# web-06 · SSTI (injection de template)

**Catégorie / Category:** Web · **Difficulté / Difficulty:** ★★★ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
`/salutation?nom=...` affiche « Bonjour `<nom>` ! ». Récupère le flag stocké dans une variable d'environnement du serveur.

### Fichiers
- `app.py` : l'application (local uniquement : `python3 app.py`, port 5006)
- `solve.py` : script de solution

### Solution
Le paramètre `nom` est inséré dans une chaîne Python **avant** qu'elle soit rendue comme template Jinja2. Jinja2 exécute alors `nom` comme du code de template.

1. Test de détection classique : `nom={{7*7}}` affiche `49` au lieu de `{{7*7}}` → confirmation de la SSTI.
2. Exploitation : en remontant depuis un objet Jinja2 jusqu'aux « builtins » Python, on peut importer `os` et lire les variables d'environnement.

```text
{{ self.__init__.__globals__.__builtins__.__import__('os').environ.get('FLAG') }}
```

### Ce qu'il faut retenir
Ne jamais construire un template à partir d'une entrée utilisateur (`render_template_string(f"...{nom}...")`). Il faut passer les données comme variables du contexte de rendu (`render_template_string(template, nom=nom)`), jamais les insérer dans le texte du template lui-même.

---

## 🇬🇧 English

### Challenge
`/salutation?nom=...` shows "Hello `<nom>`!". Recover the flag stored in a server environment variable.

### Files
- `app.py`: the app (local only: `python3 app.py`, port 5006)
- `solve.py`: solution script

### Solution
The `nom` parameter is inserted into a Python string **before** it's rendered as a Jinja2 template, so Jinja2 executes `nom` as template code. The classic `{{7*7}}` probe confirms it (`49` appears). From there, walking from a Jinja2 object up to Python's builtins lets you import `os` and read environment variables.

### Takeaway
Never build a template from user input. Pass data as render-context variables (`render_template_string(template, nom=nom)`) instead of inserting it into the template text itself.
