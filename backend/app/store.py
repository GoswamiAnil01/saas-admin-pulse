from .models import (
    AdminUser,
    DashboardSummary,
    Invoice,
    InvoiceStatus,
    MonthlyMetric,
    UserRole,
    UserStatus,
)

SEED_USERS: list[AdminUser] = [
    AdminUser(id="u-1", name="Anil Kumar", email="anil@example.com", role=UserRole.owner, status=UserStatus.active, plan="Pro"),
    AdminUser(id="u-2", name="Priya Sharma", email="priya@example.com", role=UserRole.admin, status=UserStatus.active, plan="Team"),
    AdminUser(id="u-3", name="David Lee", email="david@example.com", role=UserRole.member, status=UserStatus.active, plan="Starter"),
    AdminUser(id="u-4", name="Sara Patel", email="sara@example.com", role=UserRole.member, status=UserStatus.invited, plan="Pro"),
    AdminUser(id="u-5", name="Liam Chen", email="liam@example.com", role=UserRole.member, status=UserStatus.suspended, plan="Starter"),
]

SEED_INVOICES: list[Invoice] = [
    Invoice(id="inv-101", customer="Northstar Labs", amount_usd=299.0, status=InvoiceStatus.paid, issued_date="2026-12-01"),
    Invoice(id="inv-102", customer="MetricFlow Inc", amount_usd=149.0, status=InvoiceStatus.paid, issued_date="2026-12-05"),
    Invoice(id="inv-103", customer="CloudGrid Co", amount_usd=499.0, status=InvoiceStatus.pending, issued_date="2026-12-18"),
    Invoice(id="inv-104", customer="DevBridge", amount_usd=99.0, status=InvoiceStatus.overdue, issued_date="2026-11-28"),
]

SEED_METRICS: list[MonthlyMetric] = [
    MonthlyMetric(month="2026-08", mrr_usd=18400, active_users=412, churn_pct=2.8),
    MonthlyMetric(month="2026-09", mrr_usd=21200, active_users=468, churn_pct=2.4),
    MonthlyMetric(month="2026-10", mrr_usd=24900, active_users=530, churn_pct=2.1),
    MonthlyMetric(month="2026-11", mrr_usd=28100, active_users=594, churn_pct=1.9),
    MonthlyMetric(month="2026-12", mrr_usd=31600, active_users=655, churn_pct=1.7),
]


def compute_summary() -> DashboardSummary:
    latest = SEED_METRICS[-1]
    paid = sum(1 for inv in SEED_INVOICES if inv.status == InvoiceStatus.paid)
    pending_amt = sum(
        inv.amount_usd for inv in SEED_INVOICES if inv.status != InvoiceStatus.paid
    )
    return DashboardSummary(
        total_mrr_usd=latest.mrr_usd,
        active_users=latest.active_users,
        total_users=len(SEED_USERS),
        paid_invoices=paid,
        pending_amount_usd=pending_amt,
    )
