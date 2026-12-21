
from app import create_app


def test_home_redirects_to_login():
    app = create_app()
    app.config["WTF_CSRF_ENABLED"] = False
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 302
    assert "/login" in response.location


def test_login_page():
    app = create_app()
    app.config["WTF_CSRF_ENABLED"] = False
    client = app.test_client()

    response = client.get("/login")

    assert response.status_code == 200
    assert b"Connexion" in response.data


def test_register_page():
    app = create_app()
    app.config["WTF_CSRF_ENABLED"] = False
    client = app.test_client()

    response = client.get("/register")

    assert response.status_code == 200
    assert "Créer un compte".encode("utf-8") in response.data


def test_add_task_requires_login():
    app = create_app()
    app.config["WTF_CSRF_ENABLED"] = False
    client = app.test_client()

    response = client.post("/tasks/add")

    assert response.status_code == 302
    assert "/login" in response.location


def test_delete_task_requires_login():
    app = create_app()
    app.config["WTF_CSRF_ENABLED"] = False
    client = app.test_client()

    response = client.post("/tasks/1/delete")

    assert response.status_code == 302
    assert "/login" in response.location


def test_logout_requires_login():
    app = create_app()
    app.config["WTF_CSRF_ENABLED"] = False
    client = app.test_client()

    response = client.post("/logout")

    assert response.status_code == 302
    assert "/login" in response.location


def test_security_headers():
    app = create_app()
    client = app.test_client()

    response = client.get("/login")

    assert "form-action" in response.headers["Content-Security-Policy"]
    assert response.headers["Cross-Origin-Opener-Policy"] == "same-origin"
    assert "Permissions-Policy" in response.headers
