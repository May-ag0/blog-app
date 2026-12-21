from flask import Flask, abort, render_template

from db import get_all_posts, get_comments_for_post, get_post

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

@app.route("/post/<int:post_id>")
def post(post_id):
    post = get_post(post_id)
    if post is None:
        abort(404)
    comments = get_comments_for_post(post_id)
    return render_template("post.html", post=post, comments=comments)