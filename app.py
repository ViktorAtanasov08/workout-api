import os
import psycopg
from psycopg.rows import dict_row
from flask import Flask, jsonify, request
from datetime import date
from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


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





@app.route('/workouts/<int:workout_id>', methods=['DELETE'])
def delete_workout(workout_id):
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        row = conn.execute("DELETE FROM workouts WHERE id = %s RETURNING *", (workout_id,)).fetchone()
    if row is None:
        return jsonify({"error": "workout not found"}), 404
    return jsonify(row)

@app.route('/workouts/<int:workout_id>', methods=['GET'])
def get_workout(workout_id):
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        row = conn.execute("SELECT * FROM workouts WHERE id = %s", (workout_id,)).fetchone()
    if row is None:
        return jsonify({"error": "workout not found"}), 404
    return jsonify(row)


@app.route('/health')
def health():
    return{"status": "ok"}

@app.route('/day')
def day():
    return{ "day" : date.today()}


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)