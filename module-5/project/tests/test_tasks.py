# project/starter/tests/test_tasks.py
# Module 5 Project — Example test (starter)

def test_health_check(client):
    """Health check returns 200."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_task_routes_require_authentication(client):
    create_response = client.post("/tasks/", json={"title": "Protected task"})
    list_response = client.get("/tasks/")

    assert create_response.status_code in (401, 403)
    assert list_response.status_code in (401, 403)


def test_create_task_authenticated(client, auth_headers):
    response = client.post(
        "/tasks/",
        headers=auth_headers,
        json={
            "title": "Write tests",
            "description": "Cover auth and CRUD routes",
            "completed": False,
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Write tests"
    assert body["description"] == "Cover auth and CRUD routes"
    assert body["completed"] is False
    assert body["owner_id"] > 0
    assert "id" in body


def test_create_task_rejects_invalid_title(client, auth_headers):
    empty_title = client.post(
        "/tasks/",
        headers=auth_headers,
        json={"title": ""},
    )
    long_title = client.post(
        "/tasks/",
        headers=auth_headers,
        json={"title": "x" * 201},
    )

    assert empty_title.status_code == 422
    assert long_title.status_code == 422


def test_list_tasks_is_scoped_to_current_user(
    client,
    auth_headers,
    second_auth_headers,
):
    alice_task = client.post(
        "/tasks/",
        headers=auth_headers,
        json={"title": "Alice task"},
    )
    bob_task = client.post(
        "/tasks/",
        headers=second_auth_headers,
        json={"title": "Bob task"},
    )

    assert alice_task.status_code == 201
    assert bob_task.status_code == 201

    alice_response = client.get("/tasks/", headers=auth_headers)
    bob_response = client.get("/tasks/", headers=second_auth_headers)

    assert alice_response.status_code == 200
    assert bob_response.status_code == 200

    alice_titles = [task["title"] for task in alice_response.json()]
    bob_titles = [task["title"] for task in bob_response.json()]

    assert alice_titles == ["Alice task"]
    assert bob_titles == ["Bob task"]


def test_get_task_returns_404_for_another_users_task(
    client,
    auth_headers,
    second_auth_headers,
):
    create_response = client.post(
        "/tasks/",
        headers=auth_headers,
        json={"title": "Private task"},
    )
    task_id = create_response.json()["id"]

    bob_response = client.get(
        f"/tasks/{task_id}",
        headers=second_auth_headers,
    )

    assert bob_response.status_code == 404
    assert bob_response.json()["error"] == "NotFoundError"
    assert bob_response.json()["status_code"] == 404


def test_patch_task_updates_only_submitted_fields(client, auth_headers):
    create_response = client.post(
        "/tasks/",
        headers=auth_headers,
        json={"title": "Original", "description": "Keep this"},
    )
    task_id = create_response.json()["id"]

    patch_response = client.patch(
        f"/tasks/{task_id}",
        headers=auth_headers,
        json={"completed": True},
    )

    assert patch_response.status_code == 200
    body = patch_response.json()
    assert body["title"] == "Original"
    assert body["description"] == "Keep this"
    assert body["completed"] is True


def test_patch_task_rejects_null_title_and_completed(client, auth_headers):
    create_response = client.post(
        "/tasks/",
        headers=auth_headers,
        json={"title": "Valid task"},
    )
    task_id = create_response.json()["id"]

    title_response = client.patch(
        f"/tasks/{task_id}",
        headers=auth_headers,
        json={"title": None},
    )
    completed_response = client.patch(
        f"/tasks/{task_id}",
        headers=auth_headers,
        json={"completed": None},
    )

    assert title_response.status_code == 422
    assert completed_response.status_code == 422


def test_delete_task_removes_it_and_blocks_second_delete(client, auth_headers):
    create_response = client.post(
        "/tasks/",
        headers=auth_headers,
        json={"title": "Delete me"},
    )
    task_id = create_response.json()["id"]

    delete_response = client.delete(
        f"/tasks/{task_id}",
        headers=auth_headers,
    )
    get_response = client.get(
        f"/tasks/{task_id}",
        headers=auth_headers,
    )
    second_delete = client.delete(
        f"/tasks/{task_id}",
        headers=auth_headers,
    )

    assert delete_response.status_code == 200
    assert get_response.status_code == 404
    assert second_delete.status_code == 404


def test_suggestion_endpoint_requires_access_and_returns_mock(client, auth_headers):
    create_response = client.post(
        "/tasks/",
        headers=auth_headers,
        json={"title": "Review API"},
    )
    task_id = create_response.json()["id"]

    no_auth = client.get(f"/tasks/{task_id}/suggest")
    response = client.get(f"/tasks/{task_id}/suggest", headers=auth_headers)

    assert no_auth.status_code == 401
    assert response.status_code == 200
    body = response.json()
    assert body["task_id"] == task_id
    assert body["task_title"] == "Review API"
    assert body["suggestion"] == "Break this task into smaller steps."
    assert body["source"] == "mock-ai"
    assert "placeholder" in body["note"].lower()


def test_second_user_cannot_patch_or_delete_owned_task(
    client,
    auth_headers,
    second_auth_headers,
):
    create_response = client.post(
        "/tasks/",
        headers=auth_headers,
        json={"title": "Private task"},
    )
    task_id = create_response.json()["id"]

    patch_response = client.patch(
        f"/tasks/{task_id}",
        headers=second_auth_headers,
        json={"completed": True},
    )
    delete_response = client.delete(
        f"/tasks/{task_id}",
        headers=second_auth_headers,
    )

    assert patch_response.status_code == 404
    assert delete_response.status_code == 404