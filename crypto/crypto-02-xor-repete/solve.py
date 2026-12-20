"""Solution crypto-02 : attaque par crib (début connu 'FLAG{') sur XOR à clé répétée."""
ct = bytes.fromhex(open("cipher.hex").read().strip())
crib = b"FLAG{"

# 1. XOR du début du chiffré avec le crib -> début de la clé répétée
key_stream = bytes(c ^ p for c, p in zip(ct, crib))
print("Début du flux de clé :", key_stream)  # b'labla'

# 2. La clé se répète : on cherche la plus petite période cohérente
for n in range(1, len(key_stream)):
    if all(key_stream[i] == key_stream[i % n] for i in range(len(key_stream))):
        key = key_stream[:n]
        break
print("Clé trouvée          :", key)

# 3. Déchiffrement
plain = bytes(c ^ key[i % len(key)] for i, c in enumerate(ct))
print("Message              :", plain.decode())
