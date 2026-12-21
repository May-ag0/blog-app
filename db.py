import sqlite3

from flask import current_app


def get_connection():
    conn = sqlite3.connect(current_app.config["DATABASE"])
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(seed=True):
    """Create the tables from schema.sql, and fill them from seed.sql."""
    conn = get_connection()
    with current_app.open_resource("schema.sql", mode="r") as f:
        conn.executescript(f.read())
    if seed:
        with current_app.open_resource("seed.sql", mode="r") as f:
            conn.executescript(f.read())
    conn.commit()
    conn.close()


def get_tags_for_post(conn, post_id):
    rows = conn.execute(
        "SELECT tags.name FROM tags "
        "JOIN post_tags ON tags.id = post_tags.tag_id "
        "WHERE post_tags.post_id = ? "
        "ORDER BY tags.name",
        (post_id,),
    ).fetchall()
    return [row["name"] for row in rows]


def rows_to_posts(conn, rows):
    """Turn post rows into dictionaries, each with its list of tags."""
    posts = []
    for row in rows:
        post = dict(row)
        post["tags"] = get_tags_for_post(conn, row["id"])
        posts.append(post)
    return posts


def get_all_posts():
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, title, body, published_date FROM posts "
        "ORDER BY published_date DESC"
    ).fetchall()
    posts = rows_to_posts(conn, rows)
    conn.close()
    return posts


def tag_exists(name):
    conn = get_connection()
    row = conn.execute("SELECT 1 FROM tags WHERE name = ?", (name,)).fetchone()
    conn.close()
    return row is not None


def get_posts_by_tag(name):
    conn = get_connection()
    rows = conn.execute(
        "SELECT posts.id, posts.title, posts.body, posts.published_date "
        "FROM posts "
        "JOIN post_tags ON posts.id = post_tags.post_id "
        "JOIN tags ON tags.id = post_tags.tag_id "
        "WHERE tags.name = ? "
        "ORDER BY posts.published_date DESC",
        (name,),
    ).fetchall()
    posts = rows_to_posts(conn, rows)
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


def parse_tags(tag_text):
    """Turn 'Python, flask , python' into ['python', 'flask']."""
    tags = []
    for name in tag_text.split(","):
        name = name.strip().lower()
        if name and name not in tags:
            tags.append(name)
    return tags


def set_tags_for_post(conn, post_id, tag_names):
    conn.execute("DELETE FROM post_tags WHERE post_id = ?", (post_id,))
    for name in tag_names:
        conn.execute("INSERT OR IGNORE INTO tags (name) VALUES (?)", (name,))
        tag_id = conn.execute(
            "SELECT id FROM tags WHERE name = ?", (name,)
        ).fetchone()["id"]
        conn.execute(
            "INSERT INTO post_tags (post_id, tag_id) VALUES (?, ?)",
            (post_id, tag_id),
        )


def create_post(title, body, published_date, tag_names):
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO posts (title, body, published_date) VALUES (?, ?, ?)",
        (title, body, published_date),
    )
    post_id = cursor.lastrowid
    set_tags_for_post(conn, post_id, tag_names)
    conn.commit()
    conn.close()
    return post_id


def update_post(post_id, title, body, tag_names):
    conn = get_connection()
    conn.execute(
        "UPDATE posts SET title = ?, body = ? WHERE id = ?",
        (title, body, post_id),
    )
    set_tags_for_post(conn, post_id, tag_names)
    conn.commit()
    conn.close()


def delete_post(post_id):
    """Delete a post. Its comments and tag links are deleted too (ON DELETE CASCADE)."""
    conn = get_connection()
    conn.execute("DELETE FROM posts WHERE id = ?", (post_id,))
    conn.commit()
    conn.close()


def get_comment(comment_id):
    conn = get_connection()
    comment = conn.execute(
        "SELECT id, post_id, title, body, created_date FROM comments WHERE id = ?",
        (comment_id,),
    ).fetchone()
    conn.close()
    return comment


def delete_comment(comment_id):
    conn = get_connection()
    conn.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
    conn.commit()
    conn.close()