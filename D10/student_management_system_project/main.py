from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from dotenv import load_dotenv
import os

from file_operations import load_students
from student_operations import add_student_from_form

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Secret key for Flask sessions
app.secret_key = os.getenv("SECRET_KEY")

# Admin credentials from .env
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

# Home page
@app.route("/")
def home():

    if "admin" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))

# Admin login
@app.route("/login", methods=["GET", "POST"])
def login():

    error = None

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:

            session["admin"] = username

            return redirect(url_for("dashboard"))

        else:
            error = "Invalid username or password"

    return render_template("login.html", error=error)

# Admin dashboard
@app.route("/dashboard")
def dashboard():

    if "admin" not in session:
        return redirect(url_for("login"))

    students = load_students()

    return render_template(
        "dashboard.html",
        admin=session["admin"],
        total_students=len(students)
    )

# View students
@app.route("/students")
def view_students():

    if "admin" not in session:
        return redirect(url_for("login"))

    students = load_students()

    return render_template(
        "students.html",
        students=students
    )

# Add student
@app.route("/add", methods=["GET", "POST"])
def add_student():

    if "admin" not in session:
        return redirect(url_for("login"))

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

# Admin logout
@app.route("/logout")
def logout():

    session.pop("admin", None)

    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)