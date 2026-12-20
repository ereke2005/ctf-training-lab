# crypto-04 · PRNG faible

**Catégorie / Category:** Crypto · **Difficulté / Difficulty:** ★★★ · **Flag:** `FLAG{...}`

> Challenge original créé pour l'entraînement. / Original challenge created for training.

## 🇫🇷 Français

### Énoncé
Le serveur a chiffré le flag avec une clé XOR « aléatoire ». Une note interne a fuité : la clé vient de `random.seed(heure_unix)`. L'heure de démarrage du serveur est connue : `1765500000`.

### Fichiers
- `info.txt` : indices fuités
- `secret.enc` : flag chiffré
- `solve.py` : script de solution

### Solution
Le module `random` de Python n'est **pas** cryptographiquement sûr : à partir de la même graine (`seed`), il reproduit toujours exactement la même suite de nombres. En rejouant `random.seed(1765500000)` suivi de la même génération (16 caractères hexadécimaux), on obtient exactement la même clé que le serveur, puis on déchiffre le XOR.

```text
Clé reconstruite : 73697a22e351f56d
Flag             : FLAG{random_seed_par_le_temps_cest_predictible}
```

### Ce qu'il faut retenir
N'utilise jamais `random` (ou équivalent) pour générer un secret, un jeton de session ou une clé. Utilise un générateur cryptographique (`secrets` en Python, `crypto.randomBytes` en Node, etc.), qui ne peut pas être reconstruit même en connaissant l'heure ou l'algorithme.

---

## 🇬🇧 English

### Challenge
The server encrypted the flag with a "random" XOR key. An internal note leaked: the key comes from `random.seed(unix_time)`. The server's startup time is known: `1765500000`.

### Files
- `info.txt`: leaked hints
- `secret.enc`: encrypted flag
- `solve.py`: solution script

### Solution
Python's `random` module is **not** cryptographically secure: the same seed always reproduces the exact same sequence. Replaying `random.seed(1765500000)` followed by the same generation (16 hex characters) gives the exact same key the server used, then the XOR is decrypted.

### Takeaway
Never use `random` (or equivalent) to generate a secret, session token or key. Use a cryptographic generator (`secrets` in Python, `crypto.randomBytes` in Node, etc.), which can't be reconstructed even knowing the time or the algorithm.
