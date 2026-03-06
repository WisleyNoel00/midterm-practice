from flask import Flask, render_template, request

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Greeting page
@app.route("/hello", methods=["POST"])
def hello():
    name = request.form["name"]
    return render_template("hello.html", name=name)


if __name__ == "__main__":
    app.run(debug=True)
  
