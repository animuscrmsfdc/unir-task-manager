import pytest
from fastapi.testclient import TestClient

from app import storage
from app.main import app


@pytest.fixture(autouse=True)
def isolated_storage(tmp_path):
    storage.configure(tmp_path / "tasks.json")
    storage.reset()
    yield


@pytest.fixture
def client():
    return TestClient(app)
