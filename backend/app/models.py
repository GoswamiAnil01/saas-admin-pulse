from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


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


class AdminUserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., min_length=3, max_length=160)
    role: UserRole = UserRole.member
    status: UserStatus = UserStatus.invited
    plan: str = Field(default="Starter", min_length=1, max_length=40)


class AdminUserUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    role: Optional[UserRole] = None
    status: Optional[UserStatus] = None
    plan: Optional[str] = Field(default=None, min_length=1, max_length=40)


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
