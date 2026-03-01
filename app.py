from flask import Flask, render_template, request, redirect, jsonify
import sqlite3

app = Flask(__name__)
DB_NAME = "database.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS ventes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plateforme TEXT NOT NULL,
            article TEXT NOT NULL,
            prix REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ajouter", methods=["POST"])
def ajouter():
    plateforme = request.form["plateforme"]
    article = request.form["article"]
    prix = float(request.form["prix"])

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute(
        "INSERT INTO ventes (plateforme, article, prix) VALUES (?, ?, ?)",
        (plateforme, article, prix)
    )
    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/data")
def data():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT plateforme, SUM(prix) FROM ventes GROUP BY plateforme")
    rows = c.fetchall()
    conn.close()

    result = {"Vinted": 0, "Leboncoin": 0}
    for row in rows:
        result[row[0]] = row[1]

    return jsonify(result)

if __name__ == "__main__":
    from waitress import serve
    init_db()
    serve(app, host="0.0.0.0", port=5000)