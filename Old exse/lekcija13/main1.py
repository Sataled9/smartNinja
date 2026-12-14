from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    # 1. Sprejmi vnos
    kilometers = float(request.form.get("kms")) # string to float

    # 2. Pretvorbo/Izračun
    miles = kilometers * 0.621213

    # 3. Sporoči resultat
    result = f"{kilometers} kilometrov je {miles} milj."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run()