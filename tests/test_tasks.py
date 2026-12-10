import uuid

import pytest

from app import storage

MISSING_ID = "00000000-0000-4000-8000-000000000000"
NOT_FOUND = {"detail": "Task not found"}
DEFAULTS = {
    "description": "",
    "priority": "medium",
    "effort_hours": 0,
    "status": "pending",
    "assigned_to": "",
}
FULL = {
    "title": "Write report",
    "description": "Q3 report",
    "priority": "high",
    "effort_hours": 2.5,
    "status": "in_progress",
    "assigned_to": "Ana",
}


def make_task(client, **overrides):
    body = {"title": "Write report"}
    body.update(overrides)
    response = client.post("/tasks", json=body)
    assert response.status_code == 201
    return response.json()


def assert_uuid(value):
    assert isinstance(value, str)
    assert str(uuid.UUID(value)) == value


def test_create_full_task(client):
    # AC-01
    response = client.post("/tasks", json=FULL)
    assert response.status_code == 201
    body = response.json()
    assert_uuid(body["id"])
    assert {k: v for k, v in body.items() if k != "id"} == FULL


def test_create_defaults(client):
    # AC-02
    response = client.post("/tasks", json={"title": "Write report"})
    assert response.status_code == 201
    body = response.json()
    assert_uuid(body["id"])
    assert {k: v for k, v in body.items() if k != "id"} == {"title": "Write report", **DEFAULTS}


def test_create_generates_different_ids(client):
    # AC-03
    first = make_task(client)
    second = make_task(client, title="Second")
    assert_uuid(first["id"])
    assert_uuid(second["id"])
    assert first["id"] != second["id"]


@pytest.mark.parametrize(
    "ac, body",
    [
        ("AC-04", {"description": "no title"}),
        ("AC-05", {"title": ""}),
        ("AC-06", {"title": "x" * 101}),
        ("AC-07", {"title": "x", "description": "d" * 1001}),
        ("AC-08", {"title": "x", "effort_hours": -1}),
        ("AC-09", {"title": "x", "effort_hours": "abc"}),
        ("AC-11", {"title": "x", "effort_hours": 10001}),
        ("AC-12", {"title": "x", "priority": "urgent"}),
        ("AC-12", {"title": "x", "priority": "High"}),
        ("AC-13", {"title": "x", "status": "done"}),
        ("AC-13", {"title": "x", "status": "Pending"}),
        ("AC-16", {"title": "x", "color": "red"}),
        ("AC-17", {"id": 99, "title": "x"}),
        ("AC-17", {"id": MISSING_ID, "title": "x"}),
        ("AC-18", {"title": 123}),
        ("AC-19", {"title": "x", "assigned_to": "a" * 101}),
    ],
)
def test_create_invalid_body_returns_422(client, ac, body):
    response = client.post("/tasks", json=body)
    assert response.status_code == 422
    assert "detail" in response.json()
    assert client.get("/tasks").json() == []


@pytest.mark.parametrize("raw", ['{"title": "x", "effort_hours": NaN}', '{"title": "x", "effort_hours": Infinity}'])
def test_create_non_finite_effort_returns_422(client, raw):
    # AC-10
    response = client.post("/tasks", content=raw, headers={"Content-Type": "application/json"})
    assert response.status_code == 422
    assert client.get("/tasks").json() == []


def test_create_boundary_values_accepted(client):
    body = {"title": "x" * 100, "description": "d" * 1000, "assigned_to": "a" * 100, "effort_hours": 10000}
    response = client.post("/tasks", json=body)
    assert response.status_code == 201
    assert response.json()["title"] == "x" * 100
    assert response.json()["effort_hours"] == 10000


@pytest.mark.parametrize("priority", ["low", "medium", "high", "blocking"])
def test_create_valid_priority(client, priority):
    # AC-14
    response = client.post("/tasks", json={"title": "x", "priority": priority})
    assert response.status_code == 201
    assert response.json()["priority"] == priority


@pytest.mark.parametrize("status", ["pending", "in_progress", "in_review", "completed"])
def test_create_valid_status(client, status):
    # AC-15
    response = client.post("/tasks", json={"title": "x", "status": status})
    assert response.status_code == 201
    assert response.json()["status"] == status


def test_list_empty(client):
    # AC-20
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_list_two_in_creation_order(client):
    # AC-21
    a = make_task(client, title="A")
    b = make_task(client, title="B")
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == [a, b]


def test_get_task(client):
    # AC-22
    a = make_task(client, title="Write report")
    response = client.get(f"/tasks/{a['id']}")
    assert response.status_code == 200
    assert response.json() == a
    assert response.json()["title"] == "Write report"


def test_get_missing_returns_404(client):
    # AC-23
    response = client.get(f"/tasks/{MISSING_ID}")
    assert response.status_code == 404
    assert response.json() == NOT_FOUND


def test_get_invalid_uuid_returns_422(client):
    # AC-24
    response = client.get("/tasks/abc")
    assert response.status_code == 422
    assert "detail" in response.json()


def test_update_task(client):
    # AC-25
    a = make_task(client)
    body = {
        "title": "New",
        "priority": "blocking",
        "status": "completed",
        "effort_hours": 4,
        "assigned_to": "Luis",
        "description": "d",
    }
    response = client.put(f"/tasks/{a['id']}", json=body)
    assert response.status_code == 200
    assert response.json() == {"id": a["id"], **body}


def test_update_replaces_whole_task(client):
    # AC-26
    a = make_task(client, priority="high", assigned_to="Ana", description="old", effort_hours=3, status="in_review")
    response = client.put(f"/tasks/{a['id']}", json={"title": "New"})
    assert response.status_code == 200
    assert response.json() == {"id": a["id"], "title": "New", **DEFAULTS}


def test_update_missing_returns_404(client):
    # AC-27
    response = client.put(f"/tasks/{MISSING_ID}", json={"title": "x"})
    assert response.status_code == 404
    assert response.json() == NOT_FOUND


@pytest.mark.parametrize(
    "ac, body",
    [
        ("AC-28", {"title": ""}),
        ("AC-29", {"id": "00000000-0000-4000-8000-000000000001", "title": "x"}),
        ("AC-30", {"title": "x", "priority": "urgent"}),
    ],
)
def test_update_invalid_body_returns_422(client, ac, body):
    a = make_task(client)
    response = client.put(f"/tasks/{a['id']}", json=body)
    assert response.status_code == 422
    assert "detail" in response.json()
    assert client.get(f"/tasks/{a['id']}").json() == a


def test_update_invalid_uuid_returns_422(client):
    response = client.put("/tasks/abc", json={"title": "x"})
    assert response.status_code == 422


def test_delete_task(client):
    # AC-31
    a = make_task(client)
    response = client.delete(f"/tasks/{a['id']}")
    assert response.status_code == 204
    assert response.content == b""


def test_deleted_task_is_gone(client):
    # AC-32
    a = make_task(client)
    assert client.delete(f"/tasks/{a['id']}").status_code == 204
    response = client.get(f"/tasks/{a['id']}")
    assert response.status_code == 404
    assert response.json() == NOT_FOUND


def test_delete_missing_returns_404(client):
    # AC-33
    response = client.delete(f"/tasks/{MISSING_ID}")
    assert response.status_code == 404
    assert response.json() == NOT_FOUND


def test_delete_invalid_uuid_returns_422(client):
    response = client.delete("/tasks/abc")
    assert response.status_code == 422


def test_deleted_id_not_reused(client):
    # AC-34
    a = make_task(client, title="A")
    b = make_task(client, title="B")
    assert client.delete(f"/tasks/{b['id']}").status_code == 204
    c = make_task(client, title="C")
    assert_uuid(c["id"])
    assert c["id"] not in (a["id"], b["id"])


def test_post_then_get_in_list(client):
    # AC-35
    created = make_task(client)
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == [created]


def test_created_task_survives_reload(client):
    # AC-36
    created = make_task(client)
    storage.reload()
    response = client.get(f"/tasks/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_updated_task_survives_reload(client):
    # AC-37
    a = make_task(client)
    body = {"title": "New", "priority": "low", "status": "completed", "effort_hours": 7, "assigned_to": "Luis"}
    assert client.put(f"/tasks/{a['id']}", json=body).status_code == 200
    storage.reload()
    response = client.get(f"/tasks/{a['id']}")
    assert response.status_code == 200
    assert response.json() == {"id": a["id"], "description": "", **body}


def test_deleted_task_stays_deleted_after_reload(client):
    # AC-38
    a = make_task(client, title="A")
    b = make_task(client, title="B")
    assert client.delete(f"/tasks/{b['id']}").status_code == 204
    storage.reload()
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == [a]


def test_deleted_id_not_reused_after_reload(client):
    # AC-39
    a = make_task(client, title="A")
    b = make_task(client, title="B")
    assert client.delete(f"/tasks/{b['id']}").status_code == 204
    storage.reload()
    c = make_task(client, title="C")
    assert_uuid(c["id"])
    assert c["id"] not in (a["id"], b["id"])


def test_missing_file_gives_empty_state(client, tmp_path):
    # AC-40
    storage.configure(tmp_path / "does_not_exist.json")
    storage.reload()
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_reset_empties_data(client):
    # AC-41
    make_task(client)
    make_task(client, title="B")
    storage.reset()
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.parametrize("raw", ['{"title": "x", "effort_hours": NaN}', '{"title": "x", "effort_hours": Infinity}'])
def test_non_finite_effort_422_custom_format(client, raw):
    # AC-42
    response = client.post("/tasks", content=raw, headers={"Content-Type": "application/json"})
    assert response.status_code == 422
    detail = response.json()["detail"]
    assert isinstance(detail, list)
    assert len(detail) > 0
    for item in detail:
        assert "input" not in item
        assert "ctx" not in item
        assert set(item.keys()) == {"type", "loc", "msg"}
    assert client.get("/tasks").json() == []


def test_empty_title_422_custom_format(client):
    # AC-43
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422
    detail = response.json()["detail"]
    assert isinstance(detail, list)
    assert len(detail) > 0
    for item in detail:
        assert set(item.keys()) == {"type", "loc", "msg"}
        assert isinstance(item["loc"], list)
