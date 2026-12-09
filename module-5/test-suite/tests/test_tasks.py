# exercises/test-suite/tests/test_tasks.py
# L11 — Task API test suite
#
# Your task: Write 8+ tests for the Task CRUD API.
# Run with: pytest tests/ -v  (from the test-suite/ folder)

# Key concept: Test structure — AAA (Arrange / Act / Assert)
# Every test follows the same pattern:
#   Arrange: Set up any prerequisite state (e.g., create a task first)
#   Act:     Make the HTTP request via the TestClient
#   Assert:  Check the response status code and body


def test_create_task(client):
    """
    Test: POST /tasks creates a task and returns 201.
    """
    response = client.post("/tasks", json={"title": "Buy groceries", "completed": False})
    assert response.status_code == 201
    assert response.json()["title"] == "Buy groceries"
    assert "id" in response.json()


def test_list_tasks(client):
    """
    Test: GET /tasks returns 200 and a list.
    """
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_task_by_id(client):
    """
    Test: GET /tasks/{id} returns the created task.
    """
    post_response = client.post("/tasks", json={"title": "Buy groceries", "completed": False})
    task_id = post_response.json()["id"]
    response = client.get(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Buy groceries"


def test_get_nonexistent_task_returns_404(client):
    """
    Test: GET /tasks/9999 returns 404.
    """
    response = client.get("/tasks/9999")
    assert response.status_code == 404


def test_patch_task(client):
    """
    Test: PATCH /tasks/{id} updates only the specified fields.
    """
    post_response = client.post("/tasks", json={"title": "Buy groceries", "completed": False})
    task_id = post_response.json()["id"]
    patch_response = client.patch(f"/tasks/{task_id}", json={"completed": True})
    assert patch_response.status_code == 200
    assert patch_response.json()["completed"] is True
    assert patch_response.json()["title"] == "Buy groceries"


def test_delete_task(client):
    """
    Test: DELETE /tasks/{id} removes the task.
    """
    post_response = client.post("/tasks", json={"title": "Buy groceries", "completed": False})
    task_id = post_response.json()["id"]
    delete_response = client.delete(f"/tasks/{task_id}")
    assert delete_response.status_code == 200
    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404


def test_create_task_invalid_data_returns_422(client):
    """
    Test: POST /tasks with an empty title returns 422.
    """
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422


def test_duplicate_task_title_returns_409(client):
    """
    Test: Creating two tasks with the same title returns 409.
    """
    response1 = client.post("/tasks", json={"title": "Unique Task", "completed": False})
    response2 = client.post("/tasks", json={"title": "Unique Task", "completed": False})
    assert response2.status_code == 409