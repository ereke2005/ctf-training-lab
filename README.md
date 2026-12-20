# CTF Training Lab · Laboratoire d'entraînement CTF

🇫🇷 Challenges **originaux** (web, cryptographie, stéganographie) créés pour s'entraîner, chacun avec son énoncé, ses fichiers, un script de solution **testé** et un write-up bilingue.
🇬🇧 **Original** challenges (web, cryptography, steganography) made for practice, each with a statement, files, a **tested** solution script and a bilingual write-up.

> ⚠️ Ces challenges ne proviennent d'aucune compétition. Les applications web sont volontairement vulnérables : lance-les **uniquement en local**.
> These challenges do not come from any competition. The web apps are intentionally vulnerable: run them **locally only**.

## Challenges

| ID | Titre | Catégorie | Difficulté |
|----|-------|-----------|------------|
| [web-01](web/web-01-cookie-monster) | Cookie Monster | Web | ★☆☆ |
| [web-02](web/web-02-login-bypass) | Login Bypass | Web | ★☆☆ |
| [web-03](web/web-03-idor-factures) | IDOR Factures | Web | ★☆☆ |
| [web-04](web/web-04-path-traversal) | Path Traversal | Web | ★☆☆ |
| [web-05](web/web-05-jwt-none) | JWT alg=none | Web | ★★☆ |
| [web-06](web/web-06-ssti) | SSTI | Web | ★★★ |
| [crypto-01](crypto/crypto-01-cesar-en-chaine) | César en chaîne | Crypto | ★☆☆ |
| [crypto-02](crypto/crypto-02-xor-repete) | XOR répété | Crypto | ★★☆ |
| [crypto-03](crypto/crypto-03-vigenere) | Vigenère trahi | Crypto | ★★☆ |
| [crypto-04](crypto/crypto-04-prng-faible) | PRNG faible | Crypto | ★★★ |
| [crypto-05](crypto/crypto-05-atbash-hex) | Atbash + hex | Crypto | ★☆☆ |
| [stego-01](stego/stego-01-pixels-bavards) | Pixels bavards | Stégano | ★★☆ |
| [stego-02](stego/stego-02-chunk-png) | Chunk PNG bavard | Stégano | ★☆☆ |
| [stego-03](stego/stego-03-apres-iend) | Après IEND | Stégano | ★☆☆ |
| [stego-04](stego/stego-04-espaces-invisibles) | Espaces invisibles | Stégano | ★★☆ |

**15 / 50** publiés. Objectif à terme : 20 web · 15 crypto · 15 stégano.

## Utilisation / Usage

```bash
pip install flask pillow
cd web/web-01-cookie-monster && python3 solve.py
```

Chaque dossier contient un `README.md` avec le write-up (⚠️ spoilers). Pour ajouter un challenge, copie [`TEMPLATE.md`](TEMPLATE.md).
