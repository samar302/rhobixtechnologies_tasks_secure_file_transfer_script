import os
import json, base64, sys
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes


# Load private key
def load_private_key(user):
    with open(f"{user}_priv.pem", "rb") as f:
        return serialization.load_pem_private_key(f.read(), password=None)


def aes_decrypt(key, iv, data):
    cipher = Cipher(algorithms.AES(key), modes.CFB(iv))
    decryptor = cipher.decryptor()
    return decryptor.update(data) + decryptor.finalize()


# MAIN
if len(sys.argv) < 3:
    print("Usage: python receive_file.py <user> <encrypted_file.json>")
    exit()

user = sys.argv[1]
infile = sys.argv[2]

priv = load_private_key(user)

with open(infile, "r") as f:
    pkg = json.load(f)

# RSA decrypt AES key
aes_key = priv.decrypt(
    base64.b64decode(pkg["aes_key"]),
    padding.OAEP(
        padding.MGF1(algorithm=hashes.SHA256()),
        hashes.SHA256(),
        None
    )
)

# AES decrypt file
plaintext = aes_decrypt(
    aes_key,
    base64.b64decode(pkg["iv"]),
    base64.b64decode(pkg["data"])
)

outfile = f"files/input/decrypted_{os.path.basename(infile)}.bin"

with open(outfile, "wb") as f:
    f.write(plaintext)

print(f"[✔] File decrypted and stored: {outfile}")
