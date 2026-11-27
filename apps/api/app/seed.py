"""Idempotent seed for local/MVP demo users + sample data."""

from datetime import date
from decimal import Decimal

from sqlalchemy import select

from app.db import Base, SessionLocal, engine
from app.models.expense import Expense, ExpenseCategory
from app.models.payment import Payment, PaymentSource, PaymentStatus
from app.models.student import Student, StudentStatus, StudyForm
from app.models.user import User, UserRole
from app.pii import blind_index, encrypt_value
from app.security import hash_password


DEMO_USERS = [
    ("prorektor@finedu.uz", "Prorektor Rajabov", "executive123", UserRole.executive),
    ("buxgalter@finedu.uz", "Bosh hisobchi", "accounting123", UserRole.accounting),
    ("registrator@finedu.uz", "Registratsiya ofisi", "registration123", UserRole.registration),
    ("admin@finedu.uz", "System Admin", "admin123", UserRole.admin),
]

CATEGORIES = [
    ("Ish haqi/mukofotlar", Decimal("500000000")),
    ("IT va texnika", Decimal("120000000")),
    ("Ta’mirlash va xo‘jalik", Decimal("80000000")),
    ("Kommunal to‘lovlar", Decimal("60000000")),
    ("Tadbirlar va xizmat safarlari", Decimal("40000000")),
    ("Boshqa xarajatlar", Decimal("30000000")),
]


def run() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        for email, name, password, role in DEMO_USERS:
            if not db.scalar(select(User).where(User.email == email)):
                db.add(
                    User(
                        email=email,
                        full_name=name,
                        hashed_password=hash_password(password),
                        role=role,
                        is_active=True,
                    )
                )

        for name, limit in CATEGORIES:
            if not db.scalar(select(ExpenseCategory).where(ExpenseCategory.name == name)):
                db.add(ExpenseCategory(name=name, budget_limit=limit, is_active=True))

        samples = [
            ("T-1001", "30101850123456", "Abdullayev Ibrohim", "Axborot texnologiyalari", "Dasturiy injiniring", 3, "310-23", Decimal("12000000"), Decimal("0")),
            ("T-1002", "40102900112233", "Karimova Dilnoza", "Iqtisodiyot", "Moliya", 2, "210-24", Decimal("10000000"), Decimal("1000000")),
            ("T-1003", "51203151234567", "Toshmatov Sardor", "Axborot texnologiyalari", "Kiberxavfsizlik", 4, "410-22", Decimal("12000000"), Decimal("0")),
            ("T-1004", "29804159876543", "Aliyeva Madina", "Qurilish", "Sanoat qurilishi", 1, "110-25", Decimal("9000000"), Decimal("0")),
            ("T-1005", "30507150101010", "Rahimov Jasur", "Iqtisodiyot", "Buxgalteriya", 3, "310-23", Decimal("10000000"), Decimal("500000")),
        ]
        for code, pinfl, fio, faculty, direction, course, group, contract, discount in samples:
            if db.scalar(select(Student).where(Student.student_code == code)):
                continue
            db.add(
                Student(
                    student_code=code,
                    pinfl_encrypted=encrypt_value(pinfl),
                    pinfl_blind=blind_index(pinfl),
                    full_name=fio,
                    phone="+998901112233",
                    faculty=faculty,
                    direction=direction,
                    study_form=StudyForm.daytime,
                    course=course,
                    group_name=group,
                    contract_amount=contract,
                    discount_amount=discount,
                    opening_balance_paid=Decimal("0"),
                    academic_year="2025-2026",
                    status=StudentStatus.active,
                )
            )
        db.flush()

        s1 = db.scalar(select(Student).where(Student.student_code == "T-1001"))
        if s1 and not db.scalar(select(Payment).where(Payment.idempotency_key == "SEED:1")):
            db.add(
                Payment(
                    student_id=s1.id,
                    amount=Decimal("4000000"),
                    paid_at=date(2025, 10, 12),
                    source=PaymentSource.bank_manual,
                    status=PaymentStatus.posted,
                    idempotency_key="SEED:1",
                    purpose_raw="Kontrakt T-1001 Abdullayev JSHSHIR 30101850123456",
                    payer_name="Abdullayev Ota",
                )
            )
        if not db.scalar(select(Payment).where(Payment.idempotency_key == "SEED:UNMATCHED:1")):
            db.add(
                Payment(
                    student_id=None,
                    amount=Decimal("2500000"),
                    paid_at=date(2025, 11, 5),
                    source=PaymentSource.bank_parser,
                    status=PaymentStatus.unmatched,
                    idempotency_key="SEED:UNMATCHED:1",
                    purpose_raw="Kontrakt uchun",
                    payer_name="Noma’lum to‘lovchi",
                )
            )

        admin = db.scalar(select(User).where(User.email == "admin@finedu.uz"))
        cat = db.scalar(select(ExpenseCategory).where(ExpenseCategory.name == "IT va texnika"))
        if admin and cat and not db.scalar(select(Expense).limit(1)):
            db.add(
                Expense(
                    category_id=cat.id,
                    amount=Decimal("15000000"),
                    expense_date=date(2025, 11, 1),
                    document_ref="HF-221",
                    department="IT",
                    note="Server va tarmoq uskunalari",
                    created_by_user_id=admin.id,
                )
            )

        db.commit()
        print("Seed OK")
    finally:
        db.close()


if __name__ == "__main__":
    run()
