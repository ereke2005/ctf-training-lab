"""Solution stego-04 : stéganographie par espaces blancs.
Chaque ligne se termine par un espace (bit 0) ou une tabulation (bit 1).
Ces caractères sont invisibles à l'œil dans un éditeur de texte classique.
"""
with open("poeme.txt", "rb") as f:
    raw_lines = f.read().split(b"\n")

bits = ""
for line in raw_lines:
    if line.endswith(b"\t"):
        bits += "1"
    elif line.endswith(b" "):
        bits += "0"
    # une ligne sans espace/tabulation finale (ex: ligne vide) est ignorée

data = bytearray()
for i in range(0, len(bits) - 7, 8):
    data.append(int(bits[i:i + 8], 2))

print("Message caché :", data.decode())
