from flask import Flask, render_template, request, redirect, url_for, flash
import json
from pathlib import Path

app = Flask(__name__)
app.secret_key = "replace-with-a-secure-secret"

DATA_FILE = Path(__file__).parent / "participants.json"

def load_participants():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_participants(participants):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(participants, f, indent=2)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/register", methods=["POST"])
def register():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    session = request.form.get("session", "General Session")

    if not name or not email:
        flash("Please provide both your name and email.", "error")
        return redirect(url_for("index"))

    participants = load_participants()
    participant = {
        "name": name,
        "email": email,
        "phone": phone,
        "session": session,
    }
    participants.append(participant)
    save_participants(participants)

    flash("Thank you for registering! Your details have been saved.", "success")
    return redirect(url_for("index"))


@app.route("/participants")
def participants():
    data = load_participants()
    return render_template("participants.html", participants=data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
