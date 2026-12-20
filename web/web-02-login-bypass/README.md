# web-02 · Login Bypass

**Catégorie / Category:** Web · **Difficulté / Difficulty:** ★☆☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Le mot de passe admin est aléatoire et impossible à deviner. Connecte-toi quand même.

### Fichiers
- `app.py` : l'application (local uniquement : `python3 app.py`, port 5002)
- `solve.py` : script de solution

### Solution
La requête SQL est construite par concaténation :

```sql
SELECT username FROM users WHERE username = '<username>' AND password = '<password>'
```

En envoyant `admin' --` comme nom d'utilisateur, la requête devient :

```sql
SELECT username FROM users WHERE username = 'admin' --' AND password = '...'
```

`--` commence un commentaire SQL : la vérification du mot de passe disparaît.

```text
POST /login  username=admin' --  password=x
Réponse : Connecté en admin. FLAG{requete_preparee_svp}
```

### Correctif
Utiliser des requêtes paramétrées (route `/login-secure` dans `app.py`) : les valeurs ne sont jamais interprétées comme du SQL. Le même payload y échoue (401).

---

## 🇬🇧 English

### Challenge
The admin password is random and unguessable. Log in anyway.

### Files
- `app.py`: the app (local only: `python3 app.py`, port 5002)
- `solve.py`: solution script

### Solution
The SQL query is built by string concatenation. Sending `admin' --` as the username turns the query into `... WHERE username = 'admin' --' AND password = '...'`. The `--` starts an SQL comment, so the password check disappears.

### Fix
Use parameterized queries (the `/login-secure` route in `app.py`): values are never parsed as SQL. The same payload fails there (401).
