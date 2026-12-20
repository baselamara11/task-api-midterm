"""API tests derived from docs/API_SPEC.md (success, bad input, status update, error cases)."""
import pytest


def create_task(client, title="Write CI"):
    response = client.post("/tasks", json={"title": title})
    assert response.status_code == 201, response.text
    return response.json()


# --- 1. Success: POST /tasks -> 201, has id, new tasks start as "todo" ---------------------

def test_create_task_starts_as_todo(client):
    response = client.post("/tasks", json={"title": "Write CI"})

    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], int)
    assert body["title"] == "Write CI"
    assert body["status"] == "todo"


def test_created_task_is_listed_in_id_order(client):
    first = create_task(client, "First")
    second = create_task(client, "Second")

    response = client.get("/tasks")

    assert response.status_code == 200
    assert [task["id"] for task in response.json()] == [first["id"], second["id"]]
    assert response.json()[0] == first


# --- 2. Bad input: title must be 1-120 characters -> otherwise 422 --------------------------

@pytest.mark.parametrize(
    "payload",
    [
        {"title": ""},  # empty title (below min length 1)
        {"title": "x" * 121},  # one character over the 120 limit
        {},  # title missing entirely
    ],
    ids=["empty-title", "title-121-chars", "missing-title"],
)
def test_create_task_with_invalid_title_returns_422(client, payload):
    response = client.post("/tasks", json=payload)

    assert response.status_code == 422
    # Nothing may be stored when validation fails.
    assert client.get("/tasks").json() == []


def test_create_task_accepts_title_of_exactly_120_chars(client):
    response = client.post("/tasks", json={"title": "x" * 120})

    assert response.status_code == 201
    assert len(response.json()["title"]) == 120


# --- 3. Status update: PATCH /tasks/{id} ----------------------------------------------------

def test_patch_task_status_to_done(client):
    task = create_task(client)

    response = client.patch(f"/tasks/{task['id']}", json={"status": "done"})

    assert response.status_code == 200
    assert response.json() == {"id": task["id"], "title": task["title"], "status": "done"}
    # The change is persisted, not just echoed back.
    assert client.get("/tasks").json()[0]["status"] == "done"


def test_patch_task_through_full_status_lifecycle(client):
    task = create_task(client)

    for new_status in ["in_progress", "done", "todo"]:
        response = client.patch(f"/tasks/{task['id']}", json={"status": new_status})

        assert response.status_code == 200
        assert response.json()["status"] == new_status
        assert client.get("/tasks").json()[0]["status"] == new_status


def test_patch_task_without_status_returns_422(client):
    task = create_task(client)

    response = client.patch(f"/tasks/{task['id']}", json={})

    assert response.status_code == 422
    assert client.get("/tasks").json()[0]["status"] == "todo"


def test_patch_task_with_invalid_status_returns_422(client):
    task = create_task(client)

    response = client.patch(f"/tasks/{task['id']}", json={"status": "finished"})

    assert response.status_code == 422
    # The rejected update must not change the stored status.
    assert client.get("/tasks").json()[0]["status"] == task["status"]


# --- 4. Error cases: unknown id -> 404; DELETE success -> 204 -------------------------------

def test_patch_unknown_task_returns_404(client):
    response = client.patch("/tasks/9999", json={"status": "done"})

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_delete_unknown_task_returns_404(client):
    response = client.delete("/tasks/9999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_delete_task_returns_204_and_removes_it(client):
    task = create_task(client)

    response = client.delete(f"/tasks/{task['id']}")

    assert response.status_code == 204
    assert response.content == b""
    assert client.get("/tasks").json() == []
    # A second delete of the same id is now an unknown id.
    assert client.delete(f"/tasks/{task['id']}").status_code == 404


def test_delete_removes_only_the_target_task(client):
    first = create_task(client, "First")
    middle = create_task(client, "Middle")
    last = create_task(client, "Last")

    response = client.delete(f"/tasks/{middle['id']}")

    assert response.status_code == 204
    # The other tasks are untouched and the list stays ordered by id.
    assert client.get("/tasks").json() == [first, last]
