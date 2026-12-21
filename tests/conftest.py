import pytest

from app import app as flask_app
from db import init_db


@pytest.fixture
def app(tmp_path):
    """The Flask app, using a fresh test database for every test."""
    flask_app.config.update(
        TESTING=True,
        DATABASE=str(tmp_path / "test.db"),
    )
    with flask_app.app_context():
        init_db()
    yield flask_app


@pytest.fixture
def client(app):
    """A test client that can send requests to the app."""
    return app.test_client()