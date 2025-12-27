import base64

with open("payload.b64", "r") as f:
    b64 = f.read()

decoded = base64.b64decode(b64)

with open("decoded_payload.txt", "wb") as f:
    f.write(decoded)