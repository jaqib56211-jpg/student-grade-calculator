"""Simple Student Grade Calculator API."""
from flask import Flask, jsonify, request

app = Flask(__name__)


def calculate_grade(score):
    """Return a letter grade for a score from 0 to 100."""
    if not isinstance(score, (int, float)) or isinstance(score, bool):
        raise ValueError("Score must be a number")
    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


@app.get("/")
def home():
    return jsonify({
        "project": "Student Grade Calculator",
        "message": "API is running",
        "usage": "Send POST /grade with JSON: {\"name\": \"Ali\", \"score\": 85}"
    })


@app.post("/grade")
def grade_student():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "Student")
    score = data.get("score")
    try:
        grade = calculate_grade(score)
    except (ValueError, TypeError):
        return jsonify({"error": "score must be a number between 0 and 100"}), 400
    return jsonify({"name": name, "score": score, "grade": grade})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
