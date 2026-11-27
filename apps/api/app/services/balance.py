from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.payment import Payment, PaymentStatus
from app.models.student import Student, StudentStatus


ACTIVE_STATUSES = {StudentStatus.active, StudentStatus.new, StudentStatus.restored}


def paid_total(db: Session, student_id: int) -> Decimal:
    student = db.get(Student, student_id)
    if not student:
        return Decimal("0")
    q = db.scalar(
        select(func.coalesce(func.sum(Payment.amount), 0)).where(
            Payment.student_id == student_id,
            Payment.status == PaymentStatus.posted,
        )
    )
    return Decimal(str(q or 0)) + Decimal(str(student.opening_balance_paid or 0))


def financial_snapshot(db: Session, student: Student) -> dict:
    paid = paid_total(db, student.id)
    net = student.net_contract
    debt = max(Decimal("0"), net - paid)
    overpay = max(Decimal("0"), paid - net)
    pct = float((paid / net * 100) if net > 0 else 0)
    return {
        "contract_amount": student.contract_amount,
        "discount_amount": student.discount_amount,
        "net_contract": net,
        "paid_total": paid,
        "debt": debt,
        "overpay": overpay,
        "payment_percent": round(pct, 2),
        "counts_in_active_debt": student.status in ACTIVE_STATUSES,
    }
