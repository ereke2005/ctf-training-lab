# web-03 · IDOR Factures

**Catégorie / Category:** Web · **Difficulté / Difficulty:** ★☆☆ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Connecte-toi en tant qu'alice (jeton fourni) et consulte sa facture. Trouve un moyen de lire une facture qui n'est pas la tienne.

### Fichiers
- `app.py` : l'application (local uniquement : `python3 app.py`, port 5003)
- `solve.py` : script de solution

### Solution
L'en-tête `X-Auth-Token: alice-token` authentifie bien alice, mais la route `/facture?id=...` ne vérifie jamais que l'identifiant demandé appartient à l'utilisateur connecté. En changeant simplement l'`id` dans l'URL, on lit la facture d'un autre client.

```text
GET /facture?id=1001  -> facture d'alice
GET /facture?id=1337  -> Facture 1337 - client: admin - montant: FLAG{idor_les_ids_ne_protegent_rien}
```

### Ce qu'il faut retenir
C'est une IDOR (Insecure Direct Object Reference) : l'authentification seule ne suffit pas, il faut aussi vérifier l'autorisation sur chaque ressource demandée (« cette facture appartient-elle bien à cet utilisateur ? »).

---

## 🇬🇧 English

### Challenge
Log in as alice (token provided) and view her invoice. Find a way to read an invoice that isn't yours.

### Files
- `app.py`: the app (local only: `python3 app.py`, port 5003)
- `solve.py`: solution script

### Solution
The `X-Auth-Token: alice-token` header does authenticate alice, but `/facture?id=...` never checks that the requested id belongs to the logged-in user. Simply changing the `id` in the URL reveals another customer's invoice.

### Takeaway
This is an IDOR (Insecure Direct Object Reference): authentication alone isn't enough — every resource access needs an authorization check too ("does this invoice belong to this user?").
