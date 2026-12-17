from flask import Flask, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form.get("name")

        return "Welcome " + name

    return "This is the home page"


if __name__ == "__main__":
    app.run(debug=True)