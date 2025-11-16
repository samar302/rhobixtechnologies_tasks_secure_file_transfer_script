import os, json, base64, sys
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives import hmac

# Load receiver's public key
def load_public_key(user):
    with open("keystore.json") as f:
        db = json.load(f)

    pem = db.get(user)
    if not pem:
        print("[X] No public key found for that user!")
        exit()

    return serialization.load_pem_public_key(pem.encode())


# AES encryption
def aes_encrypt(data):
    key = os.urandom(32)
    iv = os.urandom(16)

    cipher = Cipher(algorithms.AES(key), modes.CFB(iv))
    encryptor = cipher.encryptor()
    encrypted = encryptor.update(data) + encryptor.finalize()

    return key, iv, encrypted


# RSA encrypt AES key
def rsa_encrypt_key(pub, key):
    return pub.encrypt(
        key,
        padding.OAEP(
            padding.MGF1(algorithm=hashes.SHA256()),
            hashes.SHA256(),
            None
        )
    )


# MAIN
if len(sys.argv) < 4:
    print("Usage: python send_file.py <sender> <receiver> <filepath>")
    exit()

sender = sys.argv[1]
receiver = sys.argv[2]
filepath = sys.argv[3]

with open(filepath, "rb") as f:
    filedata = f.read()

receiver_pub = load_public_key(receiver)

aes_key, iv, encrypted_data = aes_encrypt(filedata)

encrypted_aes_key = rsa_encrypt_key(receiver_pub, aes_key)

# Output package
package = {
    "sender": sender,
    "receiver": receiver,
    "aes_key": base64.b64encode(encrypted_aes_key).decode(),
    "iv": base64.b64encode(iv).decode(),
    "data": base64.b64encode(encrypted_data).decode()
}

# Save encrypted package
outfile = f"files/output/{os.path.basename(filepath)}.secure.json"

with open(outfile, "w") as f:
    json.dump(package, f, indent=4)

print(f"[✔] File encrypted and saved to: {outfile}")
