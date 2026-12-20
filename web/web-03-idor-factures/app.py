"""web-03 - IDOR Factures
Application volontairement vulnérable, créée pour l'entraînement.
Intentionally vulnerable app, created for training. Run locally only.
"""
import os
from flask import Flask, request

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "FLAG{idor_les_ids_ne_protegent_rien}")

FACTURES = {
    "1001": {"client": "alice", "montant": "42 EUR"},
    "1002": {"client": "bob", "montant": "17 EUR"},
    "1337": {"client": "admin", "montant": FLAG},
}

SESSIONS = {"alice-token": "alice", "bob-token": "bob"}


@app.route("/facture")
def facture():
    token = request.headers.get("X-Auth-Token", "")
    user = SESSIONS.get(token)
    if not user:
        return "Non authentifié. En-tête X-Auth-Token requis.", 401

    fid = request.args.get("id")
    if fid not in FACTURES:
        return "Facture introuvable.", 404

    # VULNÉRABILITÉ : aucune vérification que la facture appartient
    # bien à l'utilisateur authentifié -> Insecure Direct Object Reference.
    f = FACTURES[fid]
    return f"Facture {fid} - client: {f['client']} - montant: {f['montant']}"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5003)
