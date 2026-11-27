from datetime import datetime, timezone
from decimal import Decimal

from fastapi import APIRouter, Depends, File, HTTPException, Query, Request, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.deps import CurrentUser, DbDep, client_ip, require_roles
from app.models.payment import Payment, PaymentSource, PaymentStatus
from app.models.student import Student
from app.models.user import User, UserRole
from app.pii import blind_index
from app.schemas.common import ImportResult, MatchPaymentIn, PaymentOut
from app.services.audit import write_audit
from app.services.bank_parser import parse_upload

router = APIRouter(prefix="/payments", tags=["payments"])


def to_out(db: Session, payment: Payment) -> PaymentOut:
    name = None
    if payment.student_id:
        st = db.get(Student, payment.student_id)
        name = st.full_name if st else None
    return PaymentOut(
        id=payment.id,
        student_id=payment.student_id,
        student_name=name,
        amount=payment.amount,
        paid_at=payment.paid_at,
        source=payment.source,
        status=payment.status,
        purpose_raw=payment.purpose_raw,
        payer_name=payment.payer_name,
        external_tx_id=payment.external_tx_id,
        created_at=payment.created_at,
    )


@router.get("", response_model=list[PaymentOut])
def list_payments(
    db: DbDep,
    user: CurrentUser,
    status_filter: PaymentStatus | None = Query(default=None, alias="status"),
    student_id: int | None = None,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> list[PaymentOut]:
    stmt = select(Payment).order_by(Payment.id.desc())
    if status_filter:
        stmt = stmt.where(Payment.status == status_filter)
    if student_id:
        stmt = stmt.where(Payment.student_id == student_id)
    rows = db.scalars(stmt.offset(offset).limit(limit)).all()
    return [to_out(db, p) for p in rows]


@router.get("/unmatched", response_model=list[PaymentOut])
def unmatched(db: DbDep, user: CurrentUser, limit: int = 100) -> list[PaymentOut]:
    rows = db.scalars(
        select(Payment)
        .where(Payment.status == PaymentStatus.unmatched)
        .order_by(Payment.id.desc())
        .limit(limit)
    ).all()
    return [to_out(db, p) for p in rows]


@router.post("/unmatched/{payment_id}/match", response_model=PaymentOut)
def match_payment(
    payment_id: int,
    body: MatchPaymentIn,
    db: DbDep,
    request: Request,
    user: User = Depends(require_roles(UserRole.accounting, UserRole.admin)),
) -> PaymentOut:
    payment = db.get(Payment, payment_id)
    if not payment or payment.status != PaymentStatus.unmatched:
        raise HTTPException(status_code=404, detail="Noma’lum to‘lov topilmadi")
    student = db.get(Student, body.student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Talaba topilmadi")
    payment.student_id = student.id
    payment.status = PaymentStatus.posted
    payment.matched_by_user_id = user.id
    payment.matched_at = datetime.now(timezone.utc)
    write_audit(
        db,
        actor_user_id=user.id,
        action="match_payment",
        entity_type="payment",
        entity_id=str(payment.id),
        details=f"student_id={student.id}",
        ip_address=client_ip(request),
    )
    db.commit()
    db.refresh(payment)
    return to_out(db, payment)


@router.post("/import-statement", response_model=ImportResult)
async def import_statement(
    db: DbDep,
    request: Request,
    file: UploadFile = File(...),
    user: User = Depends(require_roles(UserRole.accounting, UserRole.admin)),
) -> ImportResult:
    try:
        rows = parse_upload(file.filename or "file.csv", file.file)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    created = 0
    skipped = 0
    errors: list[str] = []

    for row in rows:
        tx = row.external_tx_id or f"{row.paid_at}:{row.amount}:{row.purpose_raw[:80]}"
        idem = f"BANK_PARSER:{tx}"
        exists = db.scalar(select(Payment).where(Payment.idempotency_key == idem))
        if exists:
            skipped += 1
            continue

        student: Student | None = None
        if row.pinfl:
            student = db.scalar(select(Student).where(Student.pinfl_blind == blind_index(row.pinfl)))
        if not student and row.contract_hint:
            student = db.scalar(select(Student).where(Student.student_code == row.contract_hint))

        status = PaymentStatus.posted if student else PaymentStatus.unmatched
        payment = Payment(
            student_id=student.id if student else None,
            amount=Decimal(row.amount),
            paid_at=row.paid_at,
            source=PaymentSource.bank_parser,
            status=status,
            idempotency_key=idem,
            external_tx_id=row.external_tx_id,
            purpose_raw=row.purpose_raw,
            payer_name=row.payer_name,
        )
        db.add(payment)
        created += 1

    write_audit(
        db,
        actor_user_id=user.id,
        action="import_statement",
        entity_type="payment",
        details=f"created={created} skipped={skipped}",
        ip_address=client_ip(request),
    )
    db.commit()
    return ImportResult(created=created, skipped=skipped, errors=errors)
