from datetime import date

from flask import Flask, abort, flash, redirect, render_template, request, url_for

from db import add_comment, get_all_posts, get_comments_for_post, get_post

app = Flask(__name__)
app.config["DATABASE"] = "blog.db"
app.config["SECRET_KEY"] = "dev-secret-key-change-me"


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


@app.route("/post/<int:post_id>")
def post(post_id):
    post = get_post(post_id)
    if post is None:
        abort(404)
    comments = get_comments_for_post(post_id)
    return render_template("post.html", post=post, comments=comments)


@app.route("/post/<int:post_id>/comment", methods=["POST"])
def new_comment(post_id):
    post = get_post(post_id)
    if post is None:
        abort(404)

    title = request.form.get("title", "").strip()
    body = request.form.get("body", "").strip()

    errors = []
    if not title:
        errors.append("Title is required.")
    elif len(title) > 100:
        errors.append("Title can be at most 100 characters.")
    if not body:
        errors.append("Comment is required.")
    elif len(body) > 1000:
        errors.append("Comment can be at most 1000 characters.")

    if errors:
        comments = get_comments_for_post(post_id)
        return render_template(
            "post.html",
            post=post,
            comments=comments,
            errors=errors,
            form={"title": title, "body": body},
        ), 400

    add_comment(post_id, title, body, date.today().isoformat())
    flash("Your comment was added.")
    return redirect(url_for("post", post_id=post_id))


@app.route("/about")
def about():
    return render_template("about.html")