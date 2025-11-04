from flask import Flask, render_template, request, redirect, url_for
import hashlib, csv, os, datetime

app = Flask(__name__)
DATA_DIR = "data"
CSV_FILE = os.path.join(DATA_DIR, "submissions.csv")

os.makedirs(DATA_DIR, exist_ok=True)
# create CSV header if missing
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp_utc","ip","page","username_hash","password_hash","note"])

def hash_text(text: str) -> str:
    """Non-reversible hashing for demo storage."""
    if text is None:
        text = ""
    # Use SHA-256 with a fixed project salt (change if reused). This demo does NOT allow reversing.
    salt = "project_demo_salt_v1"
    return hashlib.sha256((salt + text).encode("utf-8")).hexdigest()

@app.route("/", methods=["GET"])
def index():
    # Landing shows the simulation warning and a demo login form.
    return render_template("login.html")

@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    ip = request.remote_addr or "unknown"
    ts = datetime.datetime.utcnow().isoformat()

    uname_h = hash_text(username)
    pwd_h = hash_text(password)

    note = "simulation"  # you can extend with tags if needed

    # save to CSV
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([ts, ip, request.referrer or "/", uname_h, pwd_h, note])

    # Redirect to a friendly debrief page (or results) — do not show password
    return redirect(url_for("results"))

@app.route("/results", methods=["GET"])
def results():
    # Read CSV and provide simple metrics
    total = 0
    unique_user_hashes = set()
    rows = []
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for r in reader:
                total += 1
                unique_user_hashes.add(r["username_hash"])
                rows.append(r)
    return render_template("results.html", total=total, unique=len(unique_user_hashes), rows=rows)

if __name__ == "__main__":
    app.run(debug=True)
