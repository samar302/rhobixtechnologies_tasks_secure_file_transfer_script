from flask import Flask, request, jsonify
import json, os, datetime

app = Flask(__name__)

KEYSTORE = "keystore.json"
AUDIT_LOG = "audit.log"

# Create keystore if not exists
if not os.path.exists(KEYSTORE):
    with open(KEYSTORE, "w") as f:
        json.dump({}, f)


def log_event(event):
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(AUDIT_LOG, "a") as log:
        log.write(f"[{time}] {event}\n")


@app.route("/", methods=["GET"])
def home():
    return "Secure File Transfer Server Running!"


@app.route("/register_key", methods=["POST"])
def register_key():
    data = request.get_json()

    user = data.get("user_id")
    key = data.get("public_key")

    with open(KEYSTORE, "r") as f:
        db = json.load(f)

    db[user] = key

    with open(KEYSTORE, "w") as f:
        json.dump(db, f, indent=4)

    log_event(f"Public key registered for user: {user}")
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(port=5000)
