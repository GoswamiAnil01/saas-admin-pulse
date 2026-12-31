from typing import Optional
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from .models import (
    AdminUser,
    DashboardSummary,
    Invoice,
    InvoiceStatus,
    MonthlyMetric,
)
from .store import SEED_INVOICES, SEED_METRICS, SEED_USERS, compute_summary

app = FastAPI(
    title="SaaS Admin Pulse API",
    version="0.1.0",
    description="Analytics KPIs, user/role directory, and billing invoice endpoints.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "saas-admin-pulse"}


@app.get("/api/summary", response_model=DashboardSummary)
def get_summary() -> DashboardSummary:
    return compute_summary()


@app.get("/api/metrics", response_model=list[MonthlyMetric])
def list_metrics() -> list[MonthlyMetric]:
    return SEED_METRICS


@app.get("/api/users", response_model=list[AdminUser])
def list_users() -> list[AdminUser]:
    return SEED_USERS


@app.get("/api/invoices", response_model=list[Invoice])
def list_invoices(
    status: Optional[InvoiceStatus] = Query(default=None),
) -> list[Invoice]:
    if not status:
        return SEED_INVOICES
    return [inv for inv in SEED_INVOICES if inv.status == status]
