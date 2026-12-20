# web-01 · Cookie Monster

**Catégorie / Category:** Web · **Difficulté / Difficulty:** ★☆☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Le site te prend pour un simple invité. Arrive à devenir administrateur.

### Fichiers
- `app.py` : l'application (à lancer en local : `python3 app.py`, port 5001)
- `solve.py` : script de solution

### Solution
1. Visiter `/` : le serveur dépose un cookie `session`.
2. Le décoder en base64 : `{"user": "guest", "role": "user"}`.
3. Changer `role` en `admin`, ré-encoder en base64, remplacer le cookie.
4. Visiter `/admin` : le serveur croit le cookie sans le vérifier.

```text
Cookie forgé : eyJ1c2VyIjogImd1ZXN0IiwgInJvbGUiOiAiYWRtaW4ifQ==
Réponse      : Bienvenue admin. FLAG{ne_fais_jamais_confiance_au_client}
```

### Ce qu'il faut retenir
Un cookie est une donnée client : base64 n'est ni du chiffrement ni une signature. Le rôle doit être stocké côté serveur, ou le cookie doit être signé (par exemple avec HMAC, comme le font les sessions Flask).

---

## 🇬🇧 English

### Challenge
The site thinks you are a plain guest. Become an administrator.

### Files
- `app.py`: the app (run locally: `python3 app.py`, port 5001)
- `solve.py`: solution script

### Solution
1. Visit `/`: the server sets a `session` cookie.
2. Base64-decode it: `{"user": "guest", "role": "user"}`.
3. Change `role` to `admin`, re-encode, replace the cookie.
4. Visit `/admin`: the server trusts the cookie without checking it.

### Takeaway
A cookie is client-controlled data: base64 is neither encryption nor a signature. Keep the role server-side, or sign the cookie (e.g. HMAC, as Flask sessions do).
