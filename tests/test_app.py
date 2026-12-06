from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_health():
    response = client().get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_home_page():
    response = client().get("/")
    assert response.status_code == 200
    # TODO (Mission 4): after you change MESSAGE in app.py, update this line
    # so the test checks YOUR new message.
    assert b"Hello from the CI/CD Flask Lab!" in response.data
