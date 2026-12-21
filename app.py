from flask import Flask, render_template

from db import get_all_posts

app = Flask(__name__)
app.config["DATABASE"] = "blog.db"


@app.route("/")
def index():
    posts = get_all_posts()
    return render_template("index.html", posts=posts)


@app.route("/about")
def about():
    return render_template("about.html")