# web-05 · JWT alg=none

**Catégorie / Category:** Web · **Difficulté / Difficulty:** ★★☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Récupère un jeton JWT d'invité et deviens admin, sans connaître le secret du serveur.

### Fichiers
- `app.py` : l'application (local uniquement : `python3 app.py`, port 5005)
- `solve.py` : script de solution

### Solution
Un JWT a trois parties : `en-tête.payload.signature`, chacune encodée en base64url. L'en-tête précise l'algorithme (`alg`). Ici le serveur fait confiance à l'`alg` indiqué par le client : si on met `"alg": "none"`, il saute toute vérification de signature.

1. Fabriquer un en-tête `{"alg": "none", "typ": "JWT"}` et un payload `{"role": "admin", ...}`.
2. Les encoder en base64url, les joindre par un point, laisser la signature vide.
3. Envoyer `Authorization: Bearer <en-tête>.<payload>.`

```text
Jeton forgé : <b64(header)>.<b64(payload)>.
Réponse     : Bienvenue admin. FLAG{alg_none_nest_pas_une_option}
```

### Ce qu'il faut retenir
Ne jamais laisser le client choisir l'algorithme de vérification. Les bibliothèques JWT sérieuses permettent de restreindre explicitement les algorithmes acceptés côté serveur (par exemple accepter uniquement `HS256`) ; il faut toujours le faire.

---

## 🇬🇧 English

### Challenge
Get a guest JWT and become admin, without knowing the server's secret.

### Files
- `app.py`: the app (local only: `python3 app.py`, port 5005)
- `solve.py`: solution script

### Solution
A JWT has three parts: `header.payload.signature`, each base64url-encoded. The header names the algorithm (`alg`). Here the server trusts the client-supplied `alg`: set it to `"none"` and signature verification is skipped entirely.

### Takeaway
Never let the client pick the verification algorithm. Real JWT libraries let you explicitly restrict accepted algorithms server-side (e.g. only `HS256`) — always do that.
