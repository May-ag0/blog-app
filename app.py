from datetime import date
import os
from datetime import date

from flask import Flask, abort, flash, redirect, render_template, request, url_for

from db import (
    add_comment,
    create_post,
    delete_comment,
    delete_post,
    get_all_posts,
    get_comment,
    get_comments_for_post,
    get_post,
    get_posts_by_tag,
    init_db,
    parse_tags,
    tag_exists,
    update_post,
)

app = Flask(__name__)
app.config["DATABASE"] = "blog.db"
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")


@app.cli.command("init-db")
def init_db_command():
    """Reset the database: run schema.sql and seed.sql."""
    init_db()
    print("Database initialised.")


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


def validate_post_form(form):
    title = form.get("title", "").strip()
    # Browsers send line breaks as "\r\n". Change them to "\n" so that
    # splitting on "\n\n" finds the paragraphs.
    body = form.get("body", "").replace("\r\n", "\n").strip()
    tags = form.get("tags", "").strip()

    errors = []
    if not title:
        errors.append("Title is required.")
    elif len(title) > 200:
        errors.append("Title can be at most 200 characters.")
    if not body:
        errors.append("Body is required.")

    values = {"title": title, "body": body, "tags": tags}
    return values, errors


@app.route("/post/new", methods=["GET", "POST"])
def new_post():
    if request.method == "POST":
        values, errors = validate_post_form(request.form)
        if errors:
            return render_template(
                "post_form.html", heading="Create new blog post",
                values=values, errors=errors,
            ), 400

        post_id = create_post(
            values["title"], values["body"],
            date.today().isoformat(), parse_tags(values["tags"]),
        )
        flash("Your post was created.")
        return redirect(url_for("post", post_id=post_id))

    values = {"title": "", "body": "", "tags": ""}
    return render_template(
        "post_form.html", heading="Create new blog post", values=values
    )


@app.route("/post/<int:post_id>/edit", methods=["GET", "POST"])
def edit_post(post_id):
    post = get_post(post_id)
    if post is None:
        abort(404)

    if request.method == "POST":
        values, errors = validate_post_form(request.form)
        if errors:
            return render_template(
                "post_form.html", heading="Edit blog post",
                values=values, errors=errors,
            ), 400

        update_post(post_id, values["title"], values["body"], parse_tags(values["tags"]))
        flash("Your post was updated.")
        return redirect(url_for("post", post_id=post_id))

    values = {
        "title": post["title"],
        "body": post["body"],
        "tags": ", ".join(post["tags"]),
    }
    return render_template("post_form.html", heading="Edit blog post", values=values)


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


@app.route("/post/<int:post_id>/delete", methods=["POST"])
def remove_post(post_id):
    if get_post(post_id) is None:
        abort(404)
    delete_post(post_id)
    flash("The post was deleted.")
    return redirect(url_for("index"))


@app.route("/comment/<int:comment_id>/delete", methods=["POST"])
def remove_comment(comment_id):
    comment = get_comment(comment_id)
    if comment is None:
        abort(404)
    delete_comment(comment_id)
    flash("The comment was deleted.")
    return redirect(url_for("post", post_id=comment["post_id"]))


@app.route("/tag/<name>")
def tag(name):
    if not tag_exists(name):
        abort(404)
    posts = get_posts_by_tag(name)
    return render_template("tag.html", tag_name=name, posts=posts)


@app.route("/about")
def about():
    return render_template("about.html")


@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404


@app.errorhandler(500)
def server_error(error):
    return render_template("500.html"), 500