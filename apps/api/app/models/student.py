import enum
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, Enum, Numeric, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class StudentStatus(str, enum.Enum):
    active = "active"
    new = "new"
    expelled = "expelled"
    academic_leave = "academic_leave"
    restored = "restored"


class StudyForm(str, enum.Enum):
    daytime = "daytime"
    evening = "evening"
    correspondence = "correspondence"
    remote = "remote"


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_code: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    pinfl_encrypted: Mapped[str] = mapped_column(Text)
    pinfl_blind: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(255), index=True)
    phone: Mapped[str | None] = mapped_column(String(32), nullable=True)
    faculty: Mapped[str] = mapped_column(String(128), index=True)
    direction: Mapped[str] = mapped_column(String(128))
    study_form: Mapped[StudyForm] = mapped_column(Enum(StudyForm, name="study_form", native_enum=False))
    course: Mapped[int] = mapped_column()
    group_name: Mapped[str] = mapped_column(String(64), index=True)

    contract_amount: Mapped[Decimal] = mapped_column(Numeric(18, 2), default=0)
    discount_amount: Mapped[Decimal] = mapped_column(Numeric(18, 2), default=0)
    opening_balance_paid: Mapped[Decimal] = mapped_column(Numeric(18, 2), default=0)
    academic_year: Mapped[str] = mapped_column(String(16), default="2025-2026")

    status: Mapped[StudentStatus] = mapped_column(
        Enum(StudentStatus, name="student_status", native_enum=False),
        default=StudentStatus.active,
        index=True,
    )
    order_number: Mapped[str | None] = mapped_column(String(64), nullable=True)
    order_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    status_note: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    @property
    def net_contract(self) -> Decimal:
        return max(Decimal("0"), self.contract_amount - self.discount_amount)
