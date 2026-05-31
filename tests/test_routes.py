def test_index_returns_200(client):
    response = client.get("/")
    assert response.status_code == 200


def test_login_page_returns_200(client):
    response = client.get("/login")
    assert response.status_code == 200


def test_admin_users_requires_login(client):
    response = client.get("/admin_users", follow_redirects=False)
    assert response.status_code == 302
    assert "/login" in response.headers.get("Location", "")


def test_health_without_db_returns_error(client):
    response = client.get("/health")
    # Sin MySQL en CI/local, init_db falla pero el endpoint responde.
    assert response.status_code in (200, 500)
    data = response.get_json()
    assert data["status"] in ("ok", "error")
