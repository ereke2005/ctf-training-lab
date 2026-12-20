"""web-02 - Login Bypass
Application volontairement vulnérable, créée pour l'entraînement.
Intentionally vulnerable app, created for training. Run locally only.
"""
import os
import secrets
import sqlite3

from flask import Flask, request

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "FLAG{requete_preparee_svp}")

db = sqlite3.connect(":memory:", check_same_thread=False)
db.execute("CREATE TABLE users (username TEXT, password TEXT)")
# Mot de passe aléatoire : impossible à deviner, il faut contourner la requête.
db.execute("INSERT INTO users VALUES ('admin', ?)", (secrets.token_hex(16),))
db.commit()


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    # VULNÉRABILITÉ : concaténation de chaînes -> injection SQL.
    query = (
        "SELECT username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    try:
        row = db.execute(query).fetchone()
    except sqlite3.Error as exc:
        return f"Erreur SQL : {exc}", 500
    if row and row[0] == "admin":
        return f"Connecté en admin. {FLAG}"
    return "Identifiants incorrects.", 401


@app.route("/login-secure", methods=["POST"])
def login_secure():
    """Version corrigée : requête paramétrée."""
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    row = db.execute(
        "SELECT username FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()
    if row and row[0] == "admin":
        return f"Connecté en admin. {FLAG}"
    return "Identifiants incorrects.", 401


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5002)
