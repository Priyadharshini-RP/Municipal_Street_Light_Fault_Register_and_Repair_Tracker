from flask import Flask, send_file, request, jsonify
import sqlite3
app = Flask(__name__)
conn = sqlite3.connect("data.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS faults(
id INTEGER PRIMARY KEY AUTOINCREMENT,
pole TEXT UNIQUE,
ward TEXT,
street TEXT,
fault TEXT,
status TEXT
)
""")
cursor.execute("SELECT COUNT(*) FROM faults")
count = cursor.fetchone()[0]
if count == 0:
    data = [
    ("P101","Ward 1","Anna Nagar","Bulb Fuse","Pending"),
    ("P102","Ward 2","KK Nagar","Wire Damage","Fixed"),
    ("P103","Ward 1","T Nagar","Pole Damage","Pending"),
    ("P104","Ward 3","Adyar","Switch Fault","Fixed"),
    ("P105","Ward 4","Velachery","Bulb Fuse","Pending"),
    ("P106","Ward 5","Tambaram","Wire Damage","Pending"),
    ("P107","Ward 2","Porur","Bulb Fuse","Fixed"),
    ("P108","Ward 1","Guindy","Pole Damage","Pending"),
    ("P109","Ward 6","Mylapore","Switch Fault","Fixed"),
    ("P110","Ward 4","Chrompet","Bulb Fuse","Pending"),
    ("P111","Ward 3","Ambattur","Wire Damage","Pending"),
    ("P112","Ward 2","Egmore","Bulb Fuse","Fixed"),
    ("P113","Ward 5","Perambur","Pole Damage","Pending"),
    ("P114","Ward 4","Kodambakkam","Switch Fault","Fixed"),
    ("P115","Ward 6","Pallavaram","Bulb Fuse","Pending"),
    ("P116","Ward 3","Ashok Nagar","Wire Damage","Fixed"),
    ("P117","Ward 1","Medavakkam","Bulb Fuse","Pending"),
    ("P118","Ward 2","Royapettah","Pole Damage","Fixed"),
    ("P119","Ward 5","Nungambakkam","Bulb Fuse","Pending"),
    ("P120","Ward 6","Thiruvanmiyur","Wire Damage","Fixed")
    ]
    cursor.executemany(
    "INSERT INTO faults(pole,ward,street,fault,status) VALUES(?,?,?,?,?)",
    data
    )
conn.commit()
conn.close()
@app.route("/")
def home():
    return send_file("index.html")
@app.route("/style.css")
def css():
    return send_file("style.css")
@app.route("/script.js")
def js():
    return send_file("script.js")
@app.route("/get")
def get_data():
    conn = sqlite3.connect("data.db")
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM faults").fetchall()
    conn.close()
    result = []
    for row in rows:
        result.append(dict(row))
    return jsonify(result)
@app.route("/add", methods=["POST"])
def add():
    data = request.get_json()
    if data["pole"] == "":
        return jsonify({"message":"Pole ID is required"}),400
    if len(data["pole"]) < 4:
        return jsonify({"message":"Enter a valid Pole ID"}),400
    if data["street"] == "":
        return jsonify({"message":"Street is required"}),400
    try:
        conn = sqlite3.connect("data.db")
        conn.execute(
        "INSERT INTO faults(pole,ward,street,fault,status) VALUES(?,?,?,?,?)",
        (
        data["pole"],
        data["ward"],
        data["street"],
        data["fault"],
        data["status"]
        )
        )
        conn.commit()
        conn.close()
        return jsonify({"message":"Record Added"})
    except sqlite3.IntegrityError:
        return jsonify({"message":"Pole ID already exists"}),400
@app.route("/update", methods=["POST"])
def update():
    data = request.get_json()
    conn = sqlite3.connect("data.db")
    conn.execute(
    """
    UPDATE faults
    SET pole=?,
    ward=?,
    street=?,
    fault=?,
    status=?
    WHERE id=?
    """,
    (
    data["pole"],
    data["ward"],
    data["street"],
    data["fault"],
    data["status"],
    data["id"]
    )
    )
    conn.commit()
    conn.close()
    return jsonify({"message":"Record Updated"})
if __name__ == "__main__":
    app.run(debug=True)
