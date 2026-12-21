"""End-to-end tests: use the app the way a user would, through its pages and forms."""


def test_home_page_lists_posts(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Getting ready for my first developer job interview" in response.data
    assert b"Create new blog post" in response.data


def test_post_page_shows_post_and_comments(client):
    response = client.get("/post/2")

    assert response.status_code == 200
    assert b"My first week with Git" in response.data
    assert b"Great tip" in response.data
    assert b"Edit post" in response.data


def test_missing_post_gives_404(client):
    assert client.get("/post/999").status_code == 404


def test_create_post(client):
    response = client.post(
        "/post/new",
        data={"title": "Test post", "body": "First.\r\n\r\nSecond.", "tags": "testing"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Your post was created." in response.data
    assert b"Test post" in response.data
    assert b"<p>First.</p>" in response.data
    assert b"<p>Second.</p>" in response.data


def test_create_post_without_title_shows_error(client):
    response = client.post("/post/new", data={"title": "  ", "body": "Text", "tags": ""})

    assert response.status_code == 400
    assert b"Title is required." in response.data


def test_edit_post(client):
    response = client.post(
        "/post/1/edit",
        data={"title": "Edited title", "body": "Edited body.", "tags": "career"},
        follow_redirects=True,
    )

    assert b"Your post was updated." in response.data
    assert b"Edited title" in response.data


def test_add_comment(client):
    response = client.post(
        "/post/6/comment",
        data={"title": "My comment", "body": "Very helpful."},
        follow_redirects=True,
    )

    assert b"Your comment was added." in response.data
    assert b"My comment" in response.data


def test_empty_comment_shows_error(client):
    response = client.post("/post/6/comment", data={"title": "", "body": ""})

    assert response.status_code == 400
    assert b"Title is required." in response.data
    assert b"Comment is required." in response.data


def test_tag_page_lists_posts_with_tag(client):
    response = client.get("/tag/career")

    assert response.status_code == 200
    assert b"What I learned from my summer internship" in response.data
    assert b"Keeping my code secure" not in response.data


def test_script_in_comment_is_escaped(client):
    response = client.post(
        "/post/6/comment",
        data={"title": "<script>alert('hi')</script>", "body": "Test"},
        follow_redirects=True,
    )

    assert b"<script>alert" not in response.data
    assert b"&lt;script&gt;" in response.data


def test_custom_404_page(client):
    response = client.get("/this-page-does-not-exist")

    assert response.status_code == 404
    assert b"Page not found" in response.data


def test_delete_post(client):
    response = client.post("/post/1/delete", follow_redirects=True)

    assert b"The post was deleted." in response.data
    assert client.get("/post/1").status_code == 404


def test_delete_comment(client):
    response = client.post("/comment/1/delete", follow_redirects=True)

    assert b"The comment was deleted." in response.data
    assert b"Same experience" not in response.data