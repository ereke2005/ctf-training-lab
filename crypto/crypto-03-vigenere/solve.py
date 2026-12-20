"""Solution crypto-03 : Vigenère cassé par connaissance du début en clair (crib)."""
ct = open("message.txt").read().strip()
# Indice de l'énoncé : le message clair commence toujours par "FLAG"
crib = "FLAG"

A = ord('A')


def key_letter(c_cipher: str, c_plain: str) -> str:
    return chr(((ord(c_cipher) - A) - (ord(c_plain) - A)) % 26 + A)


# 1. On ne garde que les lettres du chiffré pour aligner avec le crib
#    (la clé n'avance que sur les lettres, la ponctuation est inchangée).
cipher_letters = [c for c in ct if c.isalpha()]
key_fragment = "".join(key_letter(c, p) for c, p in zip(cipher_letters, crib))
print("Fragment de clé déduit du crib :", key_fragment)

# 2. On cherche la plus petite période qui explique ce fragment
best_period = len(key_fragment)
for period in range(1, len(key_fragment) + 1):
    candidate = key_fragment[:period]
    repeated = (candidate * (len(key_fragment) // period + 1))[: len(key_fragment)]
    if repeated == key_fragment:
        best_period = period
        break
key = key_fragment[:best_period]
print("Clé retrouvée (période %d) : %s" % (best_period, key))


def vigenere_decrypt(text: str, key: str) -> str:
    out = []
    ki = 0
    for c in text:
        if c.isalpha():
            k = ord(key[ki % len(key)]) - A
            out.append(chr((ord(c) - A - k) % 26 + A))
            ki += 1
        else:
            out.append(c)
    return "".join(out)


print("Message :", vigenere_decrypt(ct, key))
