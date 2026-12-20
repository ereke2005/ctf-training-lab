"""Solution stego-02 : lire les métadonnées textuelles (chunks tEXt) d'un PNG."""
from PIL import Image

img = Image.open("image.png")
print("Métadonnées trouvées :")
for cle, valeur in img.text.items():
    marker = "  <-- flag" if "FLAG{" in valeur else ""
    print(f"  {cle} = {valeur}{marker}")
