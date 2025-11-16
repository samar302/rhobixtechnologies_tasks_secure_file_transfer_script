from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

import sys

if len(sys.argv) < 2:
    print("Usage: python keygen.py <username>")
    exit()

username = sys.argv[1]

# Generate RSA private key
private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Save private key
with open(f"{username}_priv.pem", "wb") as f:
    f.write(private_key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.TraditionalOpenSSL,
        serialization.NoEncryption()
    ))

# Save public key
public_key = private_key.public_key()
with open(f"{username}_pub.pem", "wb") as f:
    f.write(public_key.public_bytes(
        serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo
    ))

print(f"[✔] Keys generated: {username}_priv.pem, {username}_pub.pem")
