from flask_login import FlaskLoginClient
from app import create_app
from app.extensions import db
from app.models import User
import uuid
import pytest

@pytest.fixture
def app():
    app = create_app()