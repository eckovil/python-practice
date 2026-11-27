from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    submitted = None

    if request.method == "POST":
        submitted = {
            "name": request.form.get("name", "").strip(),
            "age": request.form.get("age", "").strip(),
            "city": request.form.get("city", "").strip(),
        }
        print("Form submission:", submitted)

    return render_template("index.html", submitted=submitted)


if __name__ == "__main__":
    app.run(debug=True)