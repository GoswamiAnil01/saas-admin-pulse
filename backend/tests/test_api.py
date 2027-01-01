from fastapi.testclient import TestClient

from app.main import create_app


def test_health_and_summary() -> None:
    client = TestClient(create_app())
    assert client.get("/api/health").status_code == 200
    summary = client.get("/api/summary")
    assert summary.status_code == 200
    data = summary.json()
    assert data["total_mrr_usd"] == 31600
    assert data["active_users"] == 655
    assert data["total_users"] == 5
    assert data["paid_invoices"] == 2
    assert data["pending_amount_usd"] == 598.0


def test_user_crud_and_duplicate_email() -> None:
    client = TestClient(create_app())

    created_res = client.post(
        "/api/users",
        json={
            "name": "Maya Singh",
            "email": "maya@example.com",
            "role": "member",
            "status": "invited",
            "plan": "Pro",
        },
    )
    assert created_res.status_code == 201
    user_id = created_res.json()["id"]

    dup = client.post(
        "/api/users",
        json={"name": "Maya Dup", "email": "MAYA@example.com"},
    )
    assert dup.status_code == 409

    patched = client.patch(
        f"/api/users/{user_id}",
        json={"role": "admin", "status": "active"},
    )
    assert patched.status_code == 200
    assert patched.json()["role"] == "admin"
    assert patched.json()["status"] == "active"

    assert client.get("/api/summary").json()["total_users"] == 6
    assert client.delete(f"/api/users/{user_id}").status_code == 204
    assert client.delete(f"/api/users/{user_id}").status_code == 404
    assert client.patch("/api/users/missing", json={"plan": "Team"}).status_code == 404


def test_metrics_and_invoice_filters() -> None:
    client = TestClient(create_app())
    assert len(client.get("/api/metrics").json()) == 5
    for status, expected in [("paid", 2), ("pending", 1), ("overdue", 1)]:
        rows = client.get(f"/api/invoices?status={status}").json()
        assert len(rows) == expected
        assert all(inv["status"] == status for inv in rows)
