from flask import Flask, request, jsonify
import sqlite3
from behavior import analyze_driver_behavior  # ✅ THIS LINE WAS MISSING

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json

    vehicle_no = data['vehicle_no']
    speed = data['speed']
    signal_jump = data['signal_jump']

    rash_score, penalty = analyze_driver_behavior(speed, signal_jump)

    conn = sqlite3.connect("traffic.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR REPLACE INTO drivers
    VALUES (?, ?, ?, ?, ?)
    """, (vehicle_no, speed, signal_jump, rash_score, penalty))

    conn.commit()
    conn.close()

    return jsonify({
        "vehicle_no": vehicle_no,
        "rash_score": rash_score,
        "penalty": penalty,
        "status": "Recorded Successfully"
    })

if __name__ == "__main__":
    app.run(debug=True)
