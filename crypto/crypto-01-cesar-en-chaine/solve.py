"""Solution crypto-01 : base64 puis brute force du décalage César."""
import base64
import string

data = open("message.txt").read().strip()
decoded = base64.b64decode(data).decode()
print("Après base64 :", decoded)


def shift(text: str, k: int) -> str:
    out = ""
    for c in text:
        if c in string.ascii_letters:
            base = ord("A") if c.isupper() else ord("a")
            out += chr((ord(c) - base + k) % 26 + base)
        else:
            out += c
    return out


for k in range(26):
    candidate = shift(decoded, -k)
    marker = "  <-- flag" if candidate.startswith("FLAG{") else ""
    print(f"décalage {k:2d} : {candidate}{marker}")
