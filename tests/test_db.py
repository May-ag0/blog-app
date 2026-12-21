"""Integration tests: check that the functions in db.py work with a real database."""

import db


def test_get_all_posts_returns_seed_data_newest_first(app):
    with app.app_context():
        posts = db.get_all_posts()

    assert len(posts) == 10
    dates = [post["published_date"] for post in posts]
    assert dates == sorted(dates, reverse=True)


def test_get_post_includes_tags(app):
    with app.app_context():
        post = db.get_post(1)

    assert post["title"] == "Why I chose Python as my first language"
    assert post["tags"] == ["python", "studying"]


def test_get_post_returns_none_for_missing_post(app):
    with app.app_context():
        assert db.get_post(999) is None


def test_add_comment_saves_comment(app):
    with app.app_context():
        db.add_comment(6, "Hello", "Nice post!", "2026-12-21")
        comments = db.get_comments_for_post(6)

    assert len(comments) == 1
    assert comments[0]["title"] == "Hello"


def test_create_post_saves_post_and_new_tags(app):
    with app.app_context():
        post_id = db.create_post("New post", "Some text.", "2026-12-21", ["python", "testing"])
        post = db.get_post(post_id)

    assert post["title"] == "New post"
    assert post["tags"] == ["python", "testing"]


def test_update_post_changes_text_and_tags(app):
    with app.app_context():
        db.update_post(1, "Changed title", "Changed body.", ["career"])
        post = db.get_post(1)

    assert post["title"] == "Changed title"
    assert post["body"] == "Changed body."
    assert post["tags"] == ["career"]


def test_get_posts_by_tag(app):
    with app.app_context():
        posts = db.get_posts_by_tag("python")

    assert len(posts) == 4
    assert all("python" in post["tags"] for post in posts)


def test_parse_tags_cleans_input():
    assert db.parse_tags(" Python, flask , python,, ") == ["python", "flask"]


def test_sql_injection_is_treated_as_text(app):
    evil_title = "'); DROP TABLE posts; --"
    with app.app_context():
        post_id = db.create_post(evil_title, "Body", "2026-12-21", [])
        post = db.get_post(post_id)
        posts = db.get_all_posts()

    assert post["title"] == evil_title
    assert len(posts) == 11


def test_delete_post_also_deletes_comments(app):
    with app.app_context():
        db.delete_post(2)
        assert db.get_post(2) is None
        assert db.get_comments_for_post(2) == []


def test_delete_comment(app):
    with app.app_context():
        comment_id = db.get_comments_for_post(1)[0]["id"]
        db.delete_comment(comment_id)
        assert db.get_comments_for_post(1) == []