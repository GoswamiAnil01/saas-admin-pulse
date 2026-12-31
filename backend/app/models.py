from enum import Enum
from pydantic import BaseModel


class UserRole(str, Enum):
    owner = "owner"
    admin = "admin"
    member = "member"


class UserStatus(str, Enum):
    active = "active"
    invited = "invited"
    suspended = "suspended"


class InvoiceStatus(str, Enum):
    paid = "paid"
    pending = "pending"
    overdue = "overdue"


class AdminUser(BaseModel):
    id: str
    name: str
    email: str
    role: UserRole
    status: UserStatus
    plan: str


class Invoice(BaseModel):
    id: str
    customer: str
    amount_usd: float
    status: InvoiceStatus
    issued_date: str


class MonthlyMetric(BaseModel):
    month: str
    mrr_usd: int
    active_users: int
    churn_pct: float


class DashboardSummary(BaseModel):
    total_mrr_usd: int
    active_users: int
    total_users: int
    paid_invoices: int
    pending_amount_usd: float
