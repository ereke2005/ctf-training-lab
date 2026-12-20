"""Solution stego-03 : un fichier PNG se termine toujours par le chunk IEND.
Tout ce qui suit est ignoré par les lecteurs d'image mais reste lisible
comme simple binaire.
"""
data = open("image.png", "rb").read()
marker = b"IEND\xaeB`\x82"  # chunk IEND standard (type + CRC)
idx = data.find(marker)
if idx == -1:
    raise SystemExit("Marqueur IEND introuvable.")

after = data[idx + len(marker):]
print("Données après IEND :", after.strip().decode())
