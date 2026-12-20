"""web-05 - JWT alg=none
Application volontairement vulnérable, créée pour l'entraînement.
Intentionally vulnerable app, created for training. Run locally only.
No external JWT library needed: we hand-roll a minimal (and intentionally
unsafe) verifier to show the exact flaw.
"""
import base64
import hashlib
import hmac
import json
import os

from flask import Flask, request

app = Flask(__name__)
FLAG = os.environ.get("FLAG", "FLAG{alg_none_nest_pas_une_option}")
SECRET = os.environ.get("JWT_SECRET", "s3cret-que-le-client-ne-connait-pas")


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def b64url_decode(s: str) -> bytes:
    pad = "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s + pad)


def make_token(payload: dict) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    h = b64url(json.dumps(header).encode())
    p = b64url(json.dumps(payload).encode())
    sig = hmac.new(SECRET.encode(), f"{h}.{p}".encode(), hashlib.sha256).digest()
    return f"{h}.{p}.{b64url(sig)}"


def verify_token(token: str):
    try:
        h_raw, p_raw, sig_raw = token.split(".")
        header = json.loads(b64url_decode(h_raw))
        payload = json.loads(b64url_decode(p_raw))
    except Exception:
        return None

    alg = header.get("alg", "")
    # VULNÉRABILITÉ : le serveur fait confiance à l'algorithme indiqué
    # par le client. Avec "none", aucune vérification de signature.
    if alg.lower() == "none":
        return payload
    expected = hmac.new(SECRET.encode(), f"{h_raw}.{p_raw}".encode(), hashlib.sha256).digest()
    if hmac.compare_digest(b64url(expected), sig_raw):
        return payload
    return None


@app.route("/token")
def token():
    return make_token({"user": "guest", "role": "user"})


@app.route("/admin")
def admin():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return "En-tête Authorization: Bearer <jwt> requis.", 401
    payload = verify_token(auth[7:])
    if payload and payload.get("role") == "admin":
        return f"Bienvenue admin. {FLAG}"
    return "Accès refusé.", 403


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5005)
