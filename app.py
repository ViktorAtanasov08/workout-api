import os
import psycopg
from psycopg.rows import dict_row
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route('/')
def home():
    return "Welcome to my Docker container a new message !"


@app.route('/workouts')
def list_workouts():
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        rows = conn.execute("SELECT * FROM workouts ORDER BY id").fetchall()
    return jsonify(rows)


@app.route('/workouts', methods=['POST'])
def add_workout():
    data = request.get_json()
    for field in ["exercise", "weights_kg", "reps"]:
        if field not in data:
            return jsonify({"error": field + " is missing"}), 400
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        row = conn.execute(
            "INSERT INTO workouts (exercise, weights_kg, reps) VALUES (%s, %s, %s) RETURNING *",
            (data["exercise"], data["weights_kg"], data["reps"]),
        ).fetchone()
    return jsonify(row), 201

@app.route('/health')
def health():
    return{"status": "ok"}


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)