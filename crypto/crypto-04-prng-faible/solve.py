"""Solution crypto-04 : PRNG prévisible. Le serveur a généré sa clé avec
random.seed(heure_unix) : si on connaît (ou devine) cette heure, on
reproduit exactement la même clé.
"""
import random

seed_time = 1765500000  # donné dans info.txt (heure serveur au démarrage)
random.seed(seed_time)
token_hex = "".join(random.choice("0123456789abcdef") for _ in range(16))
key = bytes.fromhex(token_hex)
print("Clé reconstruite :", token_hex)

ct = open("secret.enc", "rb").read()
flag = bytes(b ^ key[i % len(key)] for i, b in enumerate(ct))
print("Flag             :", flag.decode())
