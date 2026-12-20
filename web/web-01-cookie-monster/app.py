"""web-01 - Cookie Monster
Application volontairement vulnérable, créée pour l'entraînement.
Intentionally vulnerable app, created for training. Run locally only.
"""
import base64
import json
import os

from flask import Flask, request, make_response

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "FLAG{ne_fais_jamais_confiance_au_client}")


def encode_session(data: dict) -> str:
    return base64.b64encode(json.dumps(data).encode()).decode()


def decode_session(value: str) -> dict:
    return json.loads(base64.b64decode(value))


@app.route("/")
def index():
    resp = make_response("Bienvenue, invité. Essaie /admin.")
    resp.set_cookie("session", encode_session({"user": "guest", "role": "user"}))
    return resp


@app.route("/admin")
def admin():
    raw = request.cookies.get("session")
    if not raw:
        return "Visite / d'abord.", 400
    try:
        session = decode_session(raw)
    except Exception:
        return "Cookie invalide.", 400
    # VULNÉRABILITÉ : le rôle vient du cookie, modifiable par le client,
    # et aucune signature ne le protège.
    if session.get("role") == "admin":
        return f"Bienvenue admin. {FLAG}"
    return "Accès refusé : réservé aux admins.", 403


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
