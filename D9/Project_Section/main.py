
from flask import Flask, render_template, request, redirect, url_for

from file_operations import load_students

from student_operations import add_student_from_form

app = Flask(__name__)

# ==================================
# HOME PAGE
# ==================================

@app.route("/")
def home():

    return render_template("home.html")

# ==================================
# VIEW STUDENTS
# ==================================

@app.route("/students")
def view_students():

    students = load_students()

    return render_template(
        "students.html",
        students=students
    )

# ==================================
# ADD STUDENT
# ==================================

@app.route("/add", methods=["GET", "POST"])
def add_student():

    error = None

    if request.method == "POST":

        students = load_students()

        error = add_student_from_form(
            students,
            request.form
        )

        if error is None:

            return redirect(url_for("view_students"))

    return render_template(
        "add_student.html",
        error=error
    )

# ==================================
# RUN FLASK APPLICATION
# ==================================

if __name__ == "__main__":

    app.run(debug=True)