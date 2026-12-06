
from flask import Flask, render_template, request, redirect, url_for
from problem1 import longest_substring_length

app = Flask(__name__)


@app.route("/")
def index():
    return redirect(url_for("input_page"))


@app.route("/qa/input")
def input_page():
    return render_template("input.html")


@app.route("/qa/result", methods=["GET", "POST"])
def result_page():
    if request.method == "POST":
        user_input = request.form.get("input_string", "")
        return redirect(url_for("result_page", input=user_input))

    user_input = request.args.get("input", "")
    result = longest_substring_length(user_input)

    return render_template(
        "result.html",
        user_input=user_input,
        result=result
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5002,
        debug=False,
        threaded=True,
        use_reloader=False
    )
