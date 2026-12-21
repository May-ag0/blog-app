# My Blog

A personal blogging application built with **Flask** and **SQLite** for the Backend Essentials course.

Visitors can read blog posts, browse posts by tag and leave comments. The blog owner can create, edit and delete posts, and delete comments.

## Features

- **Home page** listing all posts, newest first, with title, publishing date, an excerpt (first paragraph, at most 150 characters) and tags
- **Blog post page** with the full post, its tags, all comments and a form to add a new comment
- **Create and edit posts**, including tags (written as a comma-separated list, for example `python, flask`)
- **Tag page** listing all posts with a given tag. Every tag in the app links to its tag page.
- **Comment form** with validation: title and comment are required and have a maximum length
- **Delete** posts and comments, with a confirmation before deleting
- **Flash messages** confirming actions such as "Your comment was added."
- **Custom error pages** for 404 (page not found) and 500 (server error)

## Project structure

```
blog-app/
├── app.py            # Flask app: routes, validation and error handlers
├── db.py             # All database functions (the only file with SQL queries)
├── schema.sql        # CREATE TABLE statements
├── seed.sql          # Sample data: 10 posts, 7 tags and 10 comments
├── static/
│   └── style.css     # Styling
├── templates/        # Jinja2 templates
├── tests/
│   ├── conftest.py   # Test setup: a fresh test database for every test
│   ├── test_db.py    # Integration tests for db.py
│   └── test_routes.py# End-to-end tests for the main user flows
├── pytest.ini
└── requirements.txt
```

### Database

The database has four tables:

| Table       | Purpose                                                                     |
| ----------- | --------------------------------------------------------------------------- |
| `posts`     | Blog posts: title, body and publishing date                                 |
| `comments`  | Comments: title, comment text and date, linked to a post with a foreign key |
| `tags`      | Tag names (unique)                                                          |
| `post_tags` | Link table for the many-to-many relationship between posts and tags         |

Deleting a post also deletes its comments and tag links (`ON DELETE CASCADE`).

## Setup and installation

Requirements: **Python 3.10 or newer** and **Git**.

1. Clone the repository and go into the folder:
   ```
   git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   cd YOUR-REPOSITORY
   ```
2. Create and activate a virtual environment:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   On Windows, use `.venv\Scripts\activate` instead.
3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Create the database and fill it with the sample data:
   ```
   flask --app app init-db
   ```
   This runs `schema.sql` and `seed.sql` and creates the file `blog.db`. Run it again at any time to reset the database.

## Running the application

```
flask --app app run --debug
```

Then open <http://127.0.0.1:5000> in your browser. Stop the server with **Ctrl+C**.

To use your own secret key instead of the development key, set it before starting the server:

```
export SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
flask --app app run --debug
```

## Running the tests

```
python -m pytest
```

Use `python -m pytest -v` to see the name of every test.

The tests never touch `blog.db`. Each test gets its own temporary database, created from `schema.sql` and `seed.sql`, so the tests do not affect each other.

- **Integration tests** (`tests/test_db.py`) call the functions in `db.py` directly and check that the queries return and store the right data.
- **End-to-end tests** (`tests/test_routes.py`) use Flask's test client to use the app the way a user would: opening pages, creating and editing posts, adding and deleting comments, and checking that invalid forms show error messages.

## Security

- **SQL injection:** every query uses `?` placeholders, and values are passed separately. User input is never joined into an SQL string. A test (`test_sql_injection_is_treated_as_text`) checks this.
- **Script injection (XSS):** Jinja2 escapes all variables automatically, and the `|safe` filter is never used on user input. A test (`test_script_in_comment_is_escaped`) checks this.
- **Validation:** forms are checked both in the browser (`required`, `maxlength`) and on the server in Python. The server check is the one that protects the app.
- **Secret key:** Flask uses the secret key to sign the session cookie (used for flash messages). The app reads it from the `SECRET_KEY` environment variable. If it is not set, a development key is used, which is fine for running locally but must never be used in a real deployment.
- **Safe methods:** creating, editing and deleting only happen through POST requests, never through a normal link (GET).

## Known limitations

- **No login.** Anyone can create, edit and delete posts and delete comments.
- **No CSRF protection** on the forms.
- **Dates only, no times.** Posts published on the same day are not ordered by time.
- **Plain text posts.** Paragraphs are separated by an empty line, but there is no other formatting (such as bold text, links or images).
- **No pagination.** The home page shows all posts at once.

## Future improvements

- Login and logout, so that only the blog owner can write, edit and delete
- CSRF protection, for example with Flask-WTF
- Pagination on the home page and tag pages
- Markdown support in posts
- Searching posts
