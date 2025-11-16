import requests, sys

if len(sys.argv) < 3:
    print("Usage: python register_key.py <user_id> <public_key_file>")
    exit()

user_id = sys.argv[1]
keyfile = sys.argv[2]

with open(keyfile, "r") as f:
    key = f.read()

payload = {"user_id": user_id, "public_key": key}

res = requests.post("http://127.0.0.1:5000/register_key", json=payload)

if res.status_code == 200:
    print("[✔] Key registered successfully!")
else:
    print("[X] Error:", res.text)
