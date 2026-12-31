from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_and_summary() -> None:
    assert client.get("/api/health").status_code == 200
    summary = client.get("/api/summary")
    assert summary.status_code == 200
    data = summary.json()
    assert data["total_mrr_usd"] > 0
    assert data["total_users"] >= 3


def test_users_metrics_and_invoice_filter() -> None:
    assert len(client.get("/api/users").json()) >= 4
    assert len(client.get("/api/metrics").json()) >= 4
    paid = client.get("/api/invoices?status=paid").json()
    assert len(paid) >= 1
    assert all(inv["status"] == "paid" for inv in paid)
