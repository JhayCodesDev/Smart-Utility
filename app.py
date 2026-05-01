from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    password = ""
    converted = {}

    if request.method == "POST":

        if "length" in request.form:
            length = int(request.form.get("length"))
            chars = string.ascii_letters + string.digits + string.punctuation   
            password = "".join(random.choice(chars) for _ in range(length))

        if "number" in request.form:
            num = int(request.form.get("number"))
            converted = {
                "binary": bin(num),
                "hex": hex(num)
            }

    return render_template("index.html", password=password, converted=converted)


if __name__ == "__main__":
    app.run(debug=True)