from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# Database file name
DB_NAME = "pusc_database.db"


# =========================
# HOME ROUTE
# =========================
@app.route("/")
def home():
    return "PureScan AI Backend Running"


# =========================
# LOGIN API
# =========================
@app.route("/login", methods=["POST"])
def login():

    data = request.json

    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        return jsonify({
            "success": True,
            "message": "Login Successful"
        })

    else:
        return jsonify({
            "success": False,
            "message": "Invalid Email or Password"
        })


# =========================
# CHEMICALS FETCH API
# =========================
@app.route("/chemicals")
def get_chemicals():

    conn = sqlite3.connect(DB_NAME)

    # Dictionary format output
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM chemicals")

    rows = cursor.fetchall()

    conn.close()

    return jsonify([dict(row) for row in rows])


# =========================
# RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True)