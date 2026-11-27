from datetime import date, datetime
from decimal import Decimal
from typing import Any

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models.payment import PaymentSource, PaymentStatus
from app.models.student import StudentStatus, StudyForm
from app.models.user import UserRole


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginIn(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    full_name: str
    role: UserRole
    is_active: bool


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str = Field(min_length=6)
    role: UserRole


class StudentCreate(BaseModel):
    student_code: str
    pinfl: str = Field(min_length=14, max_length=14)
    full_name: str
    phone: str | None = None
    faculty: str
    direction: str
    study_form: StudyForm
    course: int = Field(ge=1, le=6)
    group_name: str
    contract_amount: Decimal = Decimal("0")
    discount_amount: Decimal = Decimal("0")
    opening_balance_paid: Decimal = Decimal("0")
    academic_year: str = "2025-2026"
    status: StudentStatus = StudentStatus.new


class StudentUpdate(BaseModel):
    full_name: str | None = None
    phone: str | None = None
    faculty: str | None = None
    direction: str | None = None
    study_form: StudyForm | None = None
    course: int | None = Field(default=None, ge=1, le=6)
    group_name: str | None = None
    contract_amount: Decimal | None = None
    discount_amount: Decimal | None = None
    academic_year: str | None = None


class StudentStatusUpdate(BaseModel):
    status: StudentStatus
    order_number: str | None = None
    order_date: date | None = None
    status_note: str | None = None


class StudentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    student_code: str
    pinfl_masked: str
    full_name: str
    phone: str | None
    faculty: str
    direction: str
    study_form: StudyForm
    course: int
    group_name: str
    contract_amount: Decimal
    discount_amount: Decimal
    academic_year: str
    status: StudentStatus
    order_number: str | None
    order_date: date | None
    finance: dict[str, Any]


class PaymentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    student_id: int | None
    student_name: str | None = None
    amount: Decimal
    paid_at: date
    source: PaymentSource
    status: PaymentStatus
    purpose_raw: str | None
    payer_name: str | None
    external_tx_id: str | None
    created_at: datetime


class MatchPaymentIn(BaseModel):
    student_id: int


class ExpenseCategoryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    budget_limit: Decimal
    is_active: bool
    spent: Decimal = Decimal("0")


class ExpenseCreate(BaseModel):
    category_id: int
    amount: Decimal
    expense_date: date
    document_ref: str | None = None
    department: str | None = None
    note: str | None = None


class ExpenseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category_id: int
    category_name: str | None = None
    amount: Decimal
    expense_date: date
    document_ref: str | None
    department: str | None
    note: str | None
    created_by_user_id: int
    created_at: datetime


class DashboardOut(BaseModel):
    active_students: int
    total_contract_net: Decimal
    total_paid: Decimal
    total_active_debt: Decimal
    payment_percent: float
    unmatched_count: int
    unmatched_amount: Decimal
    expenses_month: Decimal
    by_faculty: list[dict[str, Any]]


class AuditOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    actor_user_id: int | None
    action: str
    entity_type: str
    entity_id: str | None
    details: str | None
    ip_address: str | None
    created_at: datetime


class ImportResult(BaseModel):
    created: int
    skipped: int
    errors: list[str]
