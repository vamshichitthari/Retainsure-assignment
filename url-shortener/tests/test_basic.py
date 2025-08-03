import pytest
from app.main import app  # ensure app is a Flask instance

@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client

def test_create_short_url(client):
    response = client.post("/shorten", json={"url": "https://example.com"})
    assert response.status_code == 200
    assert "short_url" in response.get_json()

def test_redirect_short_url(client):
    post_response = client.post("/shorten", json={"url": "https://example.com"})
    short_url = post_response.get_json()["short_url"]
    short_code = short_url.split("/")[-1]

    get_response = client.get(f"/{short_code}", follow_redirects=False)
    assert get_response.status_code == 302
    assert get_response.headers["Location"] == "https://example.com"

def test_invalid_short_code(client):
    response = client.get("/nonexistent123")
    assert response.status_code == 404
