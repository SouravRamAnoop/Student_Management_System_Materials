from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():

    name = "John"
    age = 22
    course = "Python Full Stack"
    mark = 85

    courses = [
        "Python",
        "React",
        "Data Science",
        "Django"
    ]

    students = [
        {
            "student_id": 101,
            "name": "John",
            "course": "Python",
            "mark": 85
        },
        {
            "student_id": 102,
            "name": "David",
            "course": "React",
            "mark": 90
        },
        {
            "student_id": 103,
            "name": "Anu",
            "course": "Data Science",
            "mark": 78
        }
    ]

    return render_template(
        "jinja_practice.html",
        name=name,
        age=age,
        course=course,
        mark=mark,
        courses=courses,
        students=students
    )


if __name__ == "__main__":
    app.run(debug=True)