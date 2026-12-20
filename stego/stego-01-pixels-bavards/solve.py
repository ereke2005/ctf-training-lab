"""Solution stego-01 : extraction du bit de poids faible (LSB) du canal rouge."""
from PIL import Image

img = Image.open("image.png").convert("RGB")
w, h = img.size
px = img.load()

bits = []
for y in range(h):
    for x in range(w):
        bits.append(px[x, y][0] & 1)

data = bytearray()
for i in range(0, len(bits) - 7, 8):
    byte = int("".join(map(str, bits[i:i + 8])), 2)
    if byte == 0:  # terminateur nul
        break
    data.append(byte)

print("Message caché :", data.decode())
