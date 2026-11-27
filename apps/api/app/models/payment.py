import enum
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import Date, DateTime, Enum, ForeignKey, Numeric, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class PaymentSource(str, enum.Enum):
    click = "CLICK"
    payme = "PAYME"
    uzum = "UZUM"
    bank_manual = "BANK_MANUAL"
    bank_parser = "BANK_PARSER"
    opening = "OPENING"


class PaymentStatus(str, enum.Enum):
    posted = "posted"
    unmatched = "unmatched"
    void = "void"


class Payment(Base):
    """Kontur A — unified payments ledger."""

    __tablename__ = "payments"
    __table_args__ = (UniqueConstraint("idempotency_key", name="uq_payments_idempotency"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int | None] = mapped_column(ForeignKey("students.id"), nullable=True, index=True)
    amount: Mapped[Decimal] = mapped_column(Numeric(18, 2))
    paid_at: Mapped[date] = mapped_column(Date, index=True)
    source: Mapped[PaymentSource] = mapped_column(
        Enum(PaymentSource, name="payment_source", native_enum=False)
    )
    status: Mapped[PaymentStatus] = mapped_column(
        Enum(PaymentStatus, name="payment_status", native_enum=False),
        default=PaymentStatus.posted,
        index=True,
    )
    idempotency_key: Mapped[str] = mapped_column(String(255))
    external_tx_id: Mapped[str | None] = mapped_column(String(128), nullable=True)
    purpose_raw: Mapped[str | None] = mapped_column(Text, nullable=True)
    payer_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    matched_by_user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    matched_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
