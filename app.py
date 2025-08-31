from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# create db if not exists
def init_db():
    conn = sqlite3.connect("participants.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS participants (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        firstname TEXT,
        lastname TEXT,
        email TEXT,
        account_creation TEXT,
        device_type TEXT,
        btc_address TEXT
    )''')
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        firstname = request.form["firstname"]
        lastname = request.form["lastname"]
        email = request.form["email"]
        account_creation = request.form.get("account_creation", "")
        device_type = request.form["device_type"]
        btc_address = request.form["btc_address"]
        btc_address_confirm = request.form["btc_address_confirm"]

        if btc_address != btc_address_confirm:
            return "<h2 style='color:red;text-align:center;'>⚠️ Bitcoin address does not match. Please go back and try again.</h2>"

        conn = sqlite3.connect("participants.db")
        c = conn.cursor()
        c.execute("INSERT INTO participants (firstname, lastname, email, account_creation, device_type, btc_address) VALUES (?, ?, ?, ?, ?, ?)",
                  (firstname, lastname, email, account_creation, device_type, btc_address))
        conn.commit()
        conn.close()

        return f"<h2 style='color:green;text-align:center;'>🎉 Thank you {firstname}! Your entry has been submitted successfully. Good luck! 🎉</h2>"

    return render_template("index.html")

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8080)
