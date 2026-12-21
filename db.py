import sqlite3

from flask import current_app


def get_connection():
    conn = sqlite3.connect(current_app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_all_posts():
    conn = get_connection()
    posts = conn.execute(
        "SELECT id, title, body, published_date FROM posts "
        "ORDER BY published_date DESC"
    ).fetchall()
    conn.close()
    return posts