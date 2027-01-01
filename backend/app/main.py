from typing import Optional
import uuid
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

from .models import (
    AdminUser,
    AdminUserCreate,
    AdminUserUpdate,
    DashboardSummary,
    Invoice,
    InvoiceStatus,
    MonthlyMetric,
)
from .store import SEED_INVOICES, SEED_METRICS, SEED_USERS


def create_app() -> FastAPI:
    app = FastAPI(
        title="SaaS Admin Pulse API",
        version="0.2.0",
        description="Analytics KPIs, user/role CRUD, and billing invoice endpoints.",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    users: list[AdminUser] = [u.model_copy() for u in SEED_USERS]

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "service": "saas-admin-pulse"}

    @app.get("/api/summary", response_model=DashboardSummary)
    def get_summary() -> DashboardSummary:
        latest = SEED_METRICS[-1]
        paid = sum(1 for inv in SEED_INVOICES if inv.status == InvoiceStatus.paid)
        pending_amt = sum(
            inv.amount_usd for inv in SEED_INVOICES if inv.status != InvoiceStatus.paid
        )
        return DashboardSummary(
            total_mrr_usd=latest.mrr_usd,
            active_users=latest.active_users,
            total_users=len(users),
            paid_invoices=paid,
            pending_amount_usd=pending_amt,
        )

    @app.get("/api/metrics", response_model=list[MonthlyMetric])
    def list_metrics() -> list[MonthlyMetric]:
        return SEED_METRICS

    @app.get("/api/users", response_model=list[AdminUser])
    def list_users() -> list[AdminUser]:
        return users

    @app.post("/api/users", response_model=AdminUser, status_code=201)
    def create_user(payload: AdminUserCreate) -> AdminUser:
        if any(u.email.lower() == payload.email.lower() for u in users):
            raise HTTPException(status_code=409, detail="Email already exists")
        user = AdminUser(
            id=f"u-{uuid.uuid4().hex[:6]}",
            name=payload.name.strip(),
            email=payload.email.strip().lower(),
            role=payload.role,
            status=payload.status,
            plan=payload.plan.strip(),
        )
        users.append(user)
        return user

    @app.patch("/api/users/{user_id}", response_model=AdminUser)
    def update_user(user_id: str, payload: AdminUserUpdate) -> AdminUser:
        for idx, u in enumerate(users):
            if u.id == user_id:
                updated = u.model_copy(update=payload.model_dump(exclude_unset=True))
                users[idx] = updated
                return updated
        raise HTTPException(status_code=404, detail="User not found")

    @app.delete("/api/users/{user_id}", status_code=204)
    def delete_user(user_id: str) -> None:
        for idx, u in enumerate(users):
            if u.id == user_id:
                users.pop(idx)
                return
        raise HTTPException(status_code=404, detail="User not found")

    @app.get("/api/invoices", response_model=list[Invoice])
    def list_invoices(
        status: Optional[InvoiceStatus] = Query(default=None),
    ) -> list[Invoice]:
        if not status:
            return SEED_INVOICES
        return [inv for inv in SEED_INVOICES if inv.status == status]

    return app


app = create_app()
