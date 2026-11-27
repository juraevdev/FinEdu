from decimal import Decimal

from fastapi import APIRouter
from sqlalchemy import func, select

from app.deps import CurrentUser, DbDep
from app.models.expense import Expense
from app.models.payment import Payment, PaymentStatus
from app.models.student import Student, StudentStatus
from app.schemas.common import DashboardOut
from app.services.balance import ACTIVE_STATUSES, financial_snapshot

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary", response_model=DashboardOut)
def summary(db: DbDep, user: CurrentUser) -> DashboardOut:
    students = db.scalars(select(Student)).all()
    active = [s for s in students if s.status in ACTIVE_STATUSES]

    total_net = Decimal("0")
    total_paid = Decimal("0")
    total_debt = Decimal("0")
    faculty_map: dict[str, dict] = {}

    for s in students:
        fin = financial_snapshot(db, s)
        if s.status in ACTIVE_STATUSES:
            total_net += fin["net_contract"]
            total_paid += fin["paid_total"]
            total_debt += fin["debt"]
            bucket = faculty_map.setdefault(
                s.faculty,
                {"faculty": s.faculty, "students": 0, "debt": Decimal("0"), "paid": Decimal("0")},
            )
            bucket["students"] += 1
            bucket["debt"] += fin["debt"]
            bucket["paid"] += fin["paid_total"]

    unmatched = db.scalars(select(Payment).where(Payment.status == PaymentStatus.unmatched)).all()
    unmatched_amount = sum((p.amount for p in unmatched), Decimal("0"))

    expenses_month = Decimal(
        str(
            db.scalar(select(func.coalesce(func.sum(Expense.amount), 0))) or 0
        )
    )

    pct = float((total_paid / total_net * 100) if total_net > 0 else 0)
    by_faculty = [
        {
            "faculty": v["faculty"],
            "students": v["students"],
            "debt": v["debt"],
            "paid": v["paid"],
        }
        for v in sorted(faculty_map.values(), key=lambda x: x["debt"], reverse=True)
    ]

    return DashboardOut(
        active_students=len(active),
        total_contract_net=total_net,
        total_paid=total_paid,
        total_active_debt=total_debt,
        payment_percent=round(pct, 2),
        unmatched_count=len(unmatched),
        unmatched_amount=unmatched_amount,
        expenses_month=expenses_month,
        by_faculty=by_faculty,
    )
