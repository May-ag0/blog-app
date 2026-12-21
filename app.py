from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html", message="This is my first page using a template.")


@app.route("/about")
def about():
    return "This is my personal blog."