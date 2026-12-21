from flask import Flask, render_template

from db import get_all_posts

app = Flask(__name__)
app.config["DATABASE"] = "blog.db"

@app.template_filter("excerpt")
def excerpt(text, length=150):
    first_paragraph = text.split("\n\n")[0]
    if len(first_paragraph) <= length:
        return first_paragraph
    return first_paragraph[:length].rsplit(" ", 1)[0] + "..."

@app.route("/")
def index():
    posts = get_all_posts()
    return render_template("index.html", posts=posts)


@app.route("/about")
def about():
    return render_template("about.html")