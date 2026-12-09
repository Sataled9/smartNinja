#knjžnica flesk ima veuko modulov 
from flask import Flask, render_template

#Ustvarimo oject z imenom app
app = Flask(__name__)

# Root of the page
#controller/handler
@app.route("/") # v oklepaih je URL
def index():                 
    return render_template("index.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/products")
def products():
    return render_template("products.html")


if __name__ == "__main__":
    # start app code
    app.run()