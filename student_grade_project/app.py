"""Student Grade Calculator - Web App and API."""
from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)


def calculate_grade(score):
    """Return grade based on marks from 0 to 100."""
    if not isinstance(score, (int, float)) or isinstance(score, bool):
        raise ValueError("Score must be a number")

    if score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100")

    if score >= 85:
        return "A"
    elif score >= 80:
        return "A-"
    elif score >= 75:
        return "B+"
    elif score >= 70:
        return "B"
    elif score >= 65:
        return "C+"
    elif score >= 60:
        return "C"
    elif score >= 55:
        return "D+"
    elif score >= 50:
        return "D"
    else:
        return "F"


HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Student Grade Calculator</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0; font-family: Arial, sans-serif;
    background: #f1f5f9; color: #172554;
}
header {
    background: #142b52; color: white;
    padding: 24px 8%; 
}
header h1 { margin: 0; font-size: 25px; }
header p { margin-bottom: 0; color: #cbd5e1; }
main {
    max-width: 850px; margin: 55px auto; padding: 20px;
}
.card {
    background: white; padding: 35px;
    border-radius: 18px;
    box-shadow: 0 10px 35px #0f172a12;
}
h2 { margin-top: 0; }
label { display: block; margin: 22px 0 8px; font-weight: bold; }
input {
    width: 100%; padding: 14px;
    border: 1px solid #cbd5e1; border-radius: 9px;
    font-size: 16px;
}
button {
    margin-top: 25px; width: 100%; padding: 15px;
    border: 0; border-radius: 9px;
    background: #2563eb; color: white;
    font-size: 16px; font-weight: bold; cursor: pointer;
}
button:hover { background: #1d4ed8; }
#result {
    display: none; margin-top: 25px; padding: 24px;
    background: #eff6ff; border-radius: 12px;
    text-align: center;
}
#grade { font-size: 48px; font-weight: bold; color: #2563eb; }
#status { font-weight: bold; }
footer { text-align: center; color: #64748b; margin: 30px; }
</style>
</head>
<body>
<header>
    <h1>Student Grade Registers</h1>
    <p>Smart Academic Performance Management</p>
</header>
<main>
    <div class="card">
        <h2>Calculate Student grade</h2>
        <p>Enter student details below to calculate academic performance. fall 2026</p>

        <form id="gradeForm">
            <label for="name">Student Name</label>
            <input id="name" type="text" placeholder="Enter student name" required>

            <label for="score">Obtained Marks (0-100)</label>
            <input id="score" type="number" min="0" max="100"
                   placeholder="Enter marks" required>

            <button type="submit">Calculate Grade</button>
        </form>

        <div id="result">
            <h3 id="student"></h3>
            <div id="grade"></div>
            <p id="marks"></p>
            <p id="percentage"></p>
            <p id="status"></p>
        </div>
    </div>
</main>
<footer>Student Grade Calculators | Powered by Flask & Docker</footer>

<script>
document.getElementById("gradeForm").addEventListener("submit", async function(e) {
    e.preventDefault();

    const name = document.getElementById("name").value.trim();
    const score = Number(document.getElementById("score").value);

    try {
        const response = await fetch("/grade", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({name, score})
        });

        const data = await response.json();

        if (!response.ok) {
            alert(data.error || "Please enter valid marks.");
            return;
        }

        document.getElementById("result").style.display = "block";
        document.getElementById("student").textContent = data.name;
        document.getElementById("grade").textContent = data.grade;
        document.getElementById("marks").textContent =
            "Obtained Marks: " + data.score + " / 100";
        document.getElementById("percentage").textContent =
            "Percentage: " + data.score + "%";
        document.getElementById("status").textContent =
            data.grade === "F" ? "Status: Needs Improvement" : "Status: PASS";
    } catch (error) {
        alert("Unable to connect to server. Please try again.");
    }
});
</script>
</body>
</html>
"""


@app.get("/")
def home():
    return render_template_string(HTML)


@app.post("/grade")
def grade_student():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "Student")
    score = data.get("score")

    try:
        grade = calculate_grade(score)
    except (ValueError, TypeError):
        return jsonify({
            "error": "score must be a number between 0 and 100"
        }), 400

    return jsonify({"name": name, "score": score, "grade": grade})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

