"""web-04 - Path Traversal
Application volontairement vulnérable, créée pour l'entraînement.
Intentionally vulnerable app, created for training. Run locally only.
"""
import os
from flask import Flask, request

app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(BASE, "docs")
os.makedirs(DOCS, exist_ok=True)

with open(os.path.join(DOCS, "bienvenue.txt"), "w") as f:
    f.write("Bienvenue ! Consulte nos documents publics ici.\n")

SECRET = os.path.join(BASE, "secret.txt")
if not os.path.exists(SECRET):
    with open(SECRET, "w") as f:
        f.write(os.environ.get("FLAG", "FLAG{un_dossier_sans_verrou_fuit_toujours}") + "\n")


@app.route("/docs")
def docs():
    name = request.args.get("file", "bienvenue.txt")
    # VULNÉRABILITÉ : le nom de fichier n'est pas validé, on peut sortir
    # du dossier `docs` avec "../".
    path = os.path.join(DOCS, name)
    try:
        with open(path) as f:
            return f.read()
    except OSError:
        return "Fichier introuvable.", 404


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5004)
