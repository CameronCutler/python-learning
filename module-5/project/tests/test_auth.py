def register_user(client, username="alice", email="alice@example.com", password="securepassword"):
    return client.post(
        "/auth/register",
        json={"username": username, "email": email, "password": password},
    )


def login_user(client, username="alice", password="securepassword"):
    return client.post(
        "/auth/token",
        data={"username": username, "password": password},
    )


def auth_headers(client, username="alice", email="alice@example.com", password="securepassword"):
    register_response = register_user(client, username, email, password)
    assert register_response.status_code == 201

    login_response = login_user(client, username, password)
    assert login_response.status_code == 200

    token = login_response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_register_user(client):
    response = register_user(client)

    assert response.status_code == 201
    body = response.json()
    assert body["username"] == "alice"
    assert body["email"] == "alice@example.com"
    assert "id" in body
    assert "password" not in body
    assert "hashed_password" not in body


def test_duplicate_username_or_email(client):
    assert register_user(client).status_code == 201

    duplicate_username = register_user(
        client,
        username="alice",
        email="another@example.com",
    )
    duplicate_email = register_user(
        client,
        username="another",
        email="alice@example.com",
    )

    assert duplicate_username.status_code == 409
    assert duplicate_username.json()["error"] == "DuplicateError"
    assert duplicate_username.json()["status_code"] == 409
    assert duplicate_email.status_code == 409
    assert duplicate_email.json()["error"] == "DuplicateError"
    assert duplicate_email.json()["status_code"] == 409


def test_password_cannot_exceed_72_utf8_bytes(client):
    response = register_user(client, password="é" * 73)

    assert response.status_code == 422


def test_login_returns_bearer_token(client):
    assert register_user(client).status_code == 201

    response = login_user(client)

    assert response.status_code == 200
    body = response.json()
    assert "access_token" in body
    assert body["token_type"] == "bearer"


def test_login_rejects_bad_credentials(client):
    assert register_user(client).status_code == 201

    bad_username = login_user(client, username="unknown")
    bad_password = login_user(client, password="wrongpassword")

    assert bad_username.status_code == 401
    assert bad_password.status_code == 401


def test_me_requires_authentication(client):
    response = client.get("/auth/me")

    assert response.status_code in (401, 403)


def test_me_returns_registered_user(client):
    headers = auth_headers(client)

    response = client.get("/auth/me", headers=headers)

    assert response.status_code == 200
    assert response.json()["username"] == "alice"


def test_me_rejects_invalid_token(client):
    response = client.get(
        "/auth/me",
        headers={"Authorization": "Bearer not-a-valid-token"},
    )

    assert response.status_code == 401
