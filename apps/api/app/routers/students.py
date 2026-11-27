import csv
import io
from decimal import Decimal

from fastapi import APIRouter, Depends, File, HTTPException, Query, Request, UploadFile, status
from fastapi.responses import StreamingResponse
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.deps import CurrentUser, DbDep, client_ip, require_roles
from app.models.student import Student, StudentStatus, StudyForm
from app.models.user import User, UserRole
from app.pii import blind_index, decrypt_value, encrypt_value
from app.schemas.common import ImportResult, StudentCreate, StudentOut, StudentStatusUpdate, StudentUpdate
from app.services.audit import write_audit
from app.services.balance import financial_snapshot

router = APIRouter(prefix="/students", tags=["students"])


def _mask_pinfl(encrypted: str) -> str:
    try:
        raw = decrypt_value(encrypted)
        return f"{raw[:4]}******{raw[-4:]}"
    except Exception:
        return "**************"


def to_out(db: Session, student: Student) -> StudentOut:
    return StudentOut(
        id=student.id,
        student_code=student.student_code,
        pinfl_masked=_mask_pinfl(student.pinfl_encrypted),
        full_name=student.full_name,
        phone=student.phone,
        faculty=student.faculty,
        direction=student.direction,
        study_form=student.study_form,
        course=student.course,
        group_name=student.group_name,
        contract_amount=student.contract_amount,
        discount_amount=student.discount_amount,
        academic_year=student.academic_year,
        status=student.status,
        order_number=student.order_number,
        order_date=student.order_date,
        finance=financial_snapshot(db, student),
    )


@router.get("", response_model=list[StudentOut])
def list_students(
    db: DbDep,
    user: CurrentUser,
    q: str | None = None,
    faculty: str | None = None,
    status_filter: StudentStatus | None = Query(default=None, alias="status"),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> list[StudentOut]:
    stmt = select(Student).order_by(Student.id.desc())
    if q:
        like = f"%{q.strip()}%"
        stmt = stmt.where(or_(Student.full_name.ilike(like), Student.student_code.ilike(like), Student.group_name.ilike(like)))
    if faculty:
        stmt = stmt.where(Student.faculty == faculty)
    if status_filter:
        stmt = stmt.where(Student.status == status_filter)
    rows = db.scalars(stmt.offset(offset).limit(limit)).all()
    return [to_out(db, s) for s in rows]


@router.get("/export/csv")
def export_students(db: DbDep, user: CurrentUser) -> StreamingResponse:
    rows = db.scalars(select(Student).order_by(Student.id)).all()
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(
        [
            "student_code",
            "full_name",
            "faculty",
            "direction",
            "study_form",
            "course",
            "group_name",
            "contract_amount",
            "discount_amount",
            "status",
            "paid_total",
            "debt",
        ]
    )
    for s in rows:
        fin = financial_snapshot(db, s)
        writer.writerow(
            [
                s.student_code,
                s.full_name,
                s.faculty,
                s.direction,
                s.study_form.value,
                s.course,
                s.group_name,
                s.contract_amount,
                s.discount_amount,
                s.status.value,
                fin["paid_total"],
                fin["debt"],
            ]
        )
    buf.seek(0)
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=students.csv"},
    )


@router.get("/{student_id}", response_model=StudentOut)
def get_student(student_id: int, db: DbDep, user: CurrentUser) -> StudentOut:
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Talaba topilmadi")
    return to_out(db, student)


@router.post("", response_model=StudentOut, status_code=201)
def create_student(
    body: StudentCreate,
    db: DbDep,
    request: Request,
    user: User = Depends(require_roles(UserRole.registration, UserRole.admin)),
) -> StudentOut:
    pinfl = body.pinfl.strip()
    if not pinfl.isdigit() or len(pinfl) != 14:
        raise HTTPException(status_code=400, detail="JSHSHIR 14 xonali raqam bo‘lishi kerak")
    exists = db.scalar(select(Student).where(Student.pinfl_blind == blind_index(pinfl)))
    if exists:
        raise HTTPException(status_code=400, detail="Bu JSHSHIR allaqachon mavjud")
    if db.scalar(select(Student).where(Student.student_code == body.student_code)):
        raise HTTPException(status_code=400, detail="Talaba ID band")
    student = Student(
        student_code=body.student_code,
        pinfl_encrypted=encrypt_value(pinfl),
        pinfl_blind=blind_index(pinfl),
        full_name=body.full_name,
        phone=body.phone,
        faculty=body.faculty,
        direction=body.direction,
        study_form=body.study_form,
        course=body.course,
        group_name=body.group_name,
        contract_amount=body.contract_amount,
        discount_amount=body.discount_amount,
        opening_balance_paid=body.opening_balance_paid,
        academic_year=body.academic_year,
        status=body.status,
    )
    db.add(student)
    db.flush()
    write_audit(
        db,
        actor_user_id=user.id,
        action="create",
        entity_type="student",
        entity_id=str(student.id),
        details=student.full_name,
        ip_address=client_ip(request),
    )
    db.commit()
    db.refresh(student)
    return to_out(db, student)


@router.patch("/{student_id}", response_model=StudentOut)
def update_student(
    student_id: int,
    body: StudentUpdate,
    db: DbDep,
    request: Request,
    user: User = Depends(require_roles(UserRole.registration, UserRole.admin, UserRole.accounting)),
) -> StudentOut:
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Talaba topilmadi")
    data = body.model_dump(exclude_unset=True)
    # Registration fields vs accounting financial fields
    if user.role == UserRole.accounting:
        allowed = {"contract_amount", "discount_amount", "academic_year"}
        data = {k: v for k, v in data.items() if k in allowed}
    elif user.role == UserRole.registration:
        blocked = {"contract_amount", "discount_amount"}
        data = {k: v for k, v in data.items() if k not in blocked}
    for key, value in data.items():
        setattr(student, key, value)
    write_audit(
        db,
        actor_user_id=user.id,
        action="update",
        entity_type="student",
        entity_id=str(student.id),
        details=str(data),
        ip_address=client_ip(request),
    )
    db.commit()
    db.refresh(student)
    return to_out(db, student)


@router.post("/{student_id}/status", response_model=StudentOut)
def update_status(
    student_id: int,
    body: StudentStatusUpdate,
    db: DbDep,
    request: Request,
    user: User = Depends(require_roles(UserRole.registration, UserRole.admin)),
) -> StudentOut:
    student = db.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Talaba topilmadi")
    if body.status == StudentStatus.expelled and (not body.order_number or not body.order_date):
        raise HTTPException(status_code=400, detail="Chetlatish uchun buyruq № va sana majburiy")
    student.status = body.status
    student.order_number = body.order_number
    student.order_date = body.order_date
    student.status_note = body.status_note
    write_audit(
        db,
        actor_user_id=user.id,
        action="status_change",
        entity_type="student",
        entity_id=str(student.id),
        details=f"{body.status.value} order={body.order_number}",
        ip_address=client_ip(request),
    )
    db.commit()
    db.refresh(student)
    return to_out(db, student)


@router.post("/import", response_model=ImportResult)
async def import_students(
    db: DbDep,
    request: Request,
    file: UploadFile = File(...),
    user: User = Depends(require_roles(UserRole.registration, UserRole.admin)),
) -> ImportResult:
    raw = await file.read()
    text = raw.decode("utf-8-sig", errors="replace")
    reader = csv.DictReader(io.StringIO(text))
    created = 0
    skipped = 0
    errors: list[str] = []
    for i, row in enumerate(reader, start=2):
        try:
            pinfl = (row.get("pinfl") or row.get("jshshir") or "").strip()
            code = (row.get("student_code") or row.get("talaba_id") or "").strip()
            if not pinfl or not code:
                errors.append(f"Qator {i}: pinfl/student_code yo‘q")
                skipped += 1
                continue
            if db.scalar(select(Student).where(Student.pinfl_blind == blind_index(pinfl))):
                skipped += 1
                continue
            if db.scalar(select(Student).where(Student.student_code == code)):
                skipped += 1
                continue
            study_raw = (row.get("study_form") or "daytime").strip().lower()
            try:
                study_form = StudyForm(study_raw)
            except ValueError:
                study_form = StudyForm.daytime
            student = Student(
                student_code=code,
                pinfl_encrypted=encrypt_value(pinfl),
                pinfl_blind=blind_index(pinfl),
                full_name=(row.get("full_name") or row.get("fio") or "").strip(),
                phone=(row.get("phone") or None),
                faculty=(row.get("faculty") or "").strip() or "Noma’lum",
                direction=(row.get("direction") or "").strip() or "-",
                study_form=study_form,
                course=int(row.get("course") or 1),
                group_name=(row.get("group_name") or row.get("group") or "").strip() or "-",
                contract_amount=Decimal(str(row.get("contract_amount") or 0)),
                discount_amount=Decimal(str(row.get("discount_amount") or 0)),
                opening_balance_paid=Decimal(str(row.get("opening_balance_paid") or 0)),
                academic_year=(row.get("academic_year") or "2025-2026").strip(),
                status=StudentStatus.new,
            )
            db.add(student)
            created += 1
        except Exception as exc:  # noqa: BLE001
            errors.append(f"Qator {i}: {exc}")
            skipped += 1
    write_audit(
        db,
        actor_user_id=user.id,
        action="import",
        entity_type="student",
        details=f"created={created} skipped={skipped}",
        ip_address=client_ip(request),
    )
    db.commit()
    return ImportResult(created=created, skipped=skipped, errors=errors[:50])
