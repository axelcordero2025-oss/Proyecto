from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/acerca")
def acerca():
    return render_template("acerca.html")

@app.route("/consejos")
def consejos():
    return render_template("consejos.html")

@app.route("/actividades")
def actividades():
    return render_template("actividades.html")

@app.route("/reflexion")
def reflexion():
    return render_template("reflexion.html")


if __name__ == "__main__":
    app.run(debug=True, port=5000)