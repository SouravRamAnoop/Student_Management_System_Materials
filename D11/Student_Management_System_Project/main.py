
from flask import Flask, render_template, request, redirect, url_for, session

from dotenv import load_dotenv
import os

from file_operations import load_students

from student_operations import (
    add_student,
    find_student,
    search_students,
    update_student,
    delete_student
)


# Load environment variables
load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


# Home page
@app.route("/")
def home():

    if "admin" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


# Login
@app.route("/login", methods=["GET", "POST"])
def login():

    error = None

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:

            session["admin"] = username

            return redirect(url_for("dashboard"))

        error = "Invalid username or password."

    return render_template("login.html", error=error)


# Dashboard
@app.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect(url_for("login"))

    students = load_students()

    return render_template(
        "dashboard.html",
        total_students=len(students),
        admin=session["admin"]
    )


# Add student
@app.route("/add", methods=["GET", "POST"])
def add():

    if "admin" not in session:
        return redirect(url_for("login"))

    error = None

    if request.method == "POST":

        students = load_students()

        error = add_student(students, request.form)

        if error is None:
            return redirect(url_for("students"))

    return render_template("add_student.html", error=error)


# View students
@app.route("/students")
def students():

    if "admin" not in session:
        return redirect(url_for("login"))

    students = load_students()

    return render_template("students.html", students=students)


# Search student
@app.route("/search", methods=["GET", "POST"])
def search():

    if "admin" not in session:
        return redirect(url_for("login"))

    results = []

    if request.method == "POST":

        value = request.form.get("search", "").strip()

        students = load_students()

        results = search_students(students, value)

    return render_template(
        "search_student.html",
        results=results
    )


# Update student
@app.route("/update/<int:student_id>", methods=["GET", "POST"])
def update(student_id):

    if "admin" not in session:
        return redirect(url_for("login"))

    students = load_students()

    student = find_student(students, student_id)

    if student is None:
        return redirect(url_for("students"))

    error = None

    if request.method == "POST":

        error = update_student(students, student_id, request.form)

        if error is None:
            return redirect(url_for("students"))

        # Reload the student in case form values were not saved
        student = find_student(students, student_id)

    return render_template(
        "update_student.html",
        student=student,
        error=error
    )


# Delete student
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):

    if "admin" not in session:
        return redirect(url_for("login"))

    students = load_students()

    delete_student(students, student_id)

    return redirect(url_for("students"))


# Logout
@app.route("/logout")
def logout():

    session.pop("admin", None)

    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
