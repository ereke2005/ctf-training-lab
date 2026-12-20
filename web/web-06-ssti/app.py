"""web-06 - SSTI (Server-Side Template Injection)
Application volontairement vulnérable, créée pour l'entraînement.
Intentionally vulnerable app, created for training. Run locally only.
"""
import os
from flask import Flask, request, render_template_string

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "FLAG{ssti_jinja2_execution_de_code}")


@app.route("/salutation")
def salutation():
    nom = request.args.get("nom", "visiteur")
    # VULNÉRABILITÉ : le paramètre utilisateur est injecté directement
    # dans le template Jinja2 avant son rendu -> exécution de code.
    template = f"<h1>Bonjour {nom} !</h1>"
    return render_template_string(template)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5006)
