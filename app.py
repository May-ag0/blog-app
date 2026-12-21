from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "Hello, blog!"


@app.route("/about")
def about():
    return "This is my personal blog."