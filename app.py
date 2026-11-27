
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        name = request.form["name"]
        roll = request.form["roll"]

        subjects = ["Python", "Mathematics", "DBMS", "Data Structures", "Computer Networks"]

        marks = [
            float(request.form["python"]),
            float(request.form["math"]),
            float(request.form["dbms"]),
            float(request.form["ds"]),
            float(request.form["cn"])
        ]

        total = sum(marks)
        percentage = total / 5

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        if all(mark >= 35 for mark in marks):
            status = "PASS"
        else:
            status = "FAIL"

        result = {
            "name": name,
            "roll": roll,
            "subjects": subjects,
            "marks": marks,
            "total": total,
            "percentage": round(percentage, 2),
            "grade": grade,
            "status": status
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
