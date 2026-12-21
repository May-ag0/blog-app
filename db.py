import sqlite3

from flask import current_app


def get_connection():
    conn = sqlite3.connect(current_app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_all_posts():
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, title, body, published_date FROM posts "
        "ORDER BY published_date DESC"
    ).fetchall()

    posts = []
    for row in rows:
        post = dict(row)
        post["tags"] = get_tags_for_post(conn, row["id"])
        posts.append(post)

    conn.close()
    return posts

def get_tags_for_post(conn, post_id):
    rows = conn.execute(
        "SELECT tags.name FROM tags "
        "JOIN post_tags ON tags.id = post_tags.tag_id "
        "WHERE post_tags.post_id = ? "
        "ORDER BY tags.name",
        (post_id,),
    ).fetchall()
    return [row["name"] for row in rows]
