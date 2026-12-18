
import json
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, jsonify, request, render_template

HERE = Path(__file__).parent
DB_PATH = HERE / "team.db"

FAIL_PATCH = os.environ.get("FAIL_PATCH") == "1"

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                available INTEGER NOT NULL DEFAULT 0
            )
        """)

        count = conn.execute(
            "SELECT COUNT(*) FROM members"
        ).fetchone()[0]

        if count == 0:
            members = [
                ("Jayanthi", "Developer", 1),
                ("Rahul", "Designer", 1),
                ("Priya", "Tester", 0),
                ("Kiran", "Frontend Developer", 1),
                ("Sneha", "Backend Developer", 0),
                ("Arjun", "Team Lead", 1),
            ]

            conn.executemany("""
                INSERT INTO members (name, role, available)
                VALUES (?, ?, ?)
            """, members)

        conn.commit()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/members")
def list_members():
    with closing(get_db()) as conn:
        rows = conn.execute("""
            SELECT id, name, role, available
            FROM members
            ORDER BY id ASC
        """).fetchall()

    members = []

    for row in rows:
        member = dict(row)
        member["available"] = bool(member["available"])
        members.append(member)

    return jsonify(members), 200


@app.patch("/members/<int:member_id>")
def update_member(member_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON request"
        }), 400

    if "available" not in data:
        return jsonify({
            "error": "Available field is required"
        }), 400

    if type(data["available"]) is not bool:
        return jsonify({
            "error": "Available must be true or false"
        }), 400

    if FAIL_PATCH:
        return jsonify({
            "error": "Unable to update availability. Please try again."
        }), 500

    available = int(data["available"])

    with closing(get_db()) as conn:
        member = conn.execute("""
            SELECT id, name, role, available
            FROM members
            WHERE id = ?
        """, (member_id,)).fetchone()

        if member is None:
            return jsonify({
                "error": "Member not found"
            }), 404

        conn.execute("""
            UPDATE members
            SET available = ?
            WHERE id = ?
        """, (available, member_id))

        conn.commit()

        updated_member = conn.execute("""
            SELECT id, name, role, available
            FROM members
            WHERE id = ?
        """, (member_id,)).fetchone()

    result = dict(updated_member)
    result["available"] = bool(result["available"])

    return jsonify(result), 200


init_db()


if __name__ == "__main__":
    app.run(debug=True)
