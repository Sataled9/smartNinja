from flask import Flask, render_template, request, make_response
import random

app = Flask(__name__)


secret = random.randint(1, 20)


@app.route("/", methods=["GET", "POST"])
def index(): 
    if request.method == "GET":
        return render_template("index.html")

    if request.method == "POST":
        username = request.form.get("username")

        response = make_response(render_template("game.html", username=username))
                              # Key    Value
        response.set_cookie("username", username)

        return response

@app.route("/game", methods=["POST"])
def game():
    guess = int(request.form.get("guess"))

    username = request.cookies.get("username")

    if secret == guess:
       message = f"Bravo, you guessed the secret number, {secret}!"
       return render_template("game.html", message=message, username=username)

    elif secret > guess:
        message= "Try with bigger number ..."
        return render_template("game.html", message=message, username=username)

    elif secret < guess:
            message= "Try with smaller number ..."
            return render_template("game.html", message=message, username=username)
 
if __name__ == "__main__":
    app.run()