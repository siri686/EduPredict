from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import joblib

app = Flask(__name__)

# Load ML model
model = joblib.load("student_model.pkl")

# Database
conn = sqlite3.connect("students.db", check_same_thread=False)
c = conn.cursor()

# Table
c.execute('''
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    attendance INTEGER,
    quiz INTEGER,
    assignment INTEGER,
    final_exam INTEGER,
    level TEXT
)
''')
conn.commit()
# After table creation
c.execute('''
DELETE FROM students
WHERE id NOT IN (
    SELECT MIN(id)
    FROM students
    GROUP BY name
)
''')
conn.commit()

# ---------------- HOME ----------------
@app.route('/')
def home():
    return render_template("index.html")

# ---------------- PREDICT ----------------
@app.route('/predict', methods=['POST'])
def predict():
    name = request.form['name']
    attendance = int(request.form['attendance'])
    quiz = int(request.form['quiz'])
    assignment = int(request.form['assignment'])
    final_exam = int(request.form['final_exam'])

    features = [[attendance, quiz, assignment, final_exam]]
    predicted_level = model.predict(features)[0]

    if predicted_level == "Strong":
        recommendation = "Excellent! Keep it up."
    elif predicted_level == "Average":
        recommendation = "Practice more to improve."
    else:
        recommendation = "Needs serious improvement."

    c.execute('''
        INSERT INTO students(name, attendance, quiz, assignment, final_exam, level)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (name, attendance, quiz, assignment, final_exam, predicted_level))
    conn.commit()

    student_id = c.lastrowid
    return redirect(url_for("student_dashboard", student_id=student_id))

# ---------------- STUDENT DASHBOARD ----------------
@app.route('/student/<int:student_id>')
def student_dashboard(student_id):
    c.execute("SELECT * FROM students WHERE id=?", (student_id,))
    row = c.fetchone()

    if not row:
        return "Student Not Found"

    student = {
        "id": row[0],
        "name": row[1],
        "attendance": row[2],
        "quiz": row[3],
        "assignment": row[4],
        "final_exam": row[5],
        "level": row[6]
    }

    recommendation = "Practice more" if student["level"] == "Weak" else "Keep improving"

    return render_template(
        "student_dashboard.html",
        student=student,
        recommendation=recommendation
    )

# ---------------- LOGIN ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        name = request.form['name']
        c.execute("SELECT id FROM students WHERE name=?", (name,))
        row = c.fetchone()
        if row:
            return redirect(f"/student/{row[0]}")
        else:
            return "Student Not Found"
    return render_template("login.html")

# ---------------- TEACHER DASHBOARD ----------------

@app.route('/teacher')
def teacher_dashboard():
    # Remove duplicates based on name
    c.execute('''
    DELETE FROM students
    WHERE id NOT IN (
        SELECT MIN(id)
        FROM students
        GROUP BY name
    )
    ''')
    conn.commit()

    # Now fetch all students
    c.execute("SELECT * FROM students")
    rows = c.fetchall()
    # ...

    students = []
    for row in rows:
        students.append({
            "id": row[0],
            "name": row[1],
            "attendance": row[2],
            "quiz": row[3],
            "assignment": row[4],
            "final_exam": row[5],
            "level": row[6]
        })

    # ✅ FIX: CREATE pie_data dictionary
    pie_data = {"Strong": 0, "Average": 0, "Weak": 0}
    for s in students:
        if s["level"] in pie_data:
            pie_data[s["level"]] += 1

    return render_template(
        "teacher_dashboard.html",
        students=students,
        pie_data=pie_data   # ✅ THIS WAS MISSING
    )


# ---------------- ✅ DELETE STUDENT ----------------
@app.route('/delete/<int:student_id>')
def delete_student(student_id):
    c.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    return redirect('/teacher')

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
