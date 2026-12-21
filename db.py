import sqlite3

from flask import current_app


def get_connection():
    conn = sqlite3.connect(current_app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_tags_for_post(conn, post_id):
    rows = conn.execute(
        "SELECT tags.name FROM tags "
        "JOIN post_tags ON tags.id = post_tags.tag_id "
        "WHERE post_tags.post_id = ? "
        "ORDER BY tags.name",
        (post_id,),
    ).fetchall()
    return [row["name"] for row in rows]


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


def get_post(post_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT id, title, body, published_date FROM posts WHERE id = ?",
        (post_id,),
    ).fetchone()

    if row is None:
        conn.close()
        return None

    post = dict(row)
    post["tags"] = get_tags_for_post(conn, post_id)
    conn.close()
    return post


def get_comments_for_post(post_id):
    conn = get_connection()
    comments = conn.execute(
        "SELECT id, title, body, created_date FROM comments "
        "WHERE post_id = ? ORDER BY created_date",
        (post_id,),
    ).fetchall()
    conn.close()
    return comments


def add_comment(post_id, title, body, created_date):
    conn = get_connection()
    conn.execute(
        "INSERT INTO comments (post_id, title, body, created_date) "
        "VALUES (?, ?, ?, ?)",
        (post_id, title, body, created_date),
    )
    conn.commit()
    conn.close()