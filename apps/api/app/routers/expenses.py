from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.deps import CurrentUser, DbDep, client_ip, require_roles
from app.models.expense import Expense, ExpenseCategory
from app.models.user import User, UserRole
from app.schemas.common import ExpenseCategoryOut, ExpenseCreate, ExpenseOut
from app.services.audit import write_audit

router = APIRouter(prefix="/expenses", tags=["expenses"])


def category_spent(db: Session, category_id: int) -> Decimal:
    val = db.scalar(
        select(func.coalesce(func.sum(Expense.amount), 0)).where(Expense.category_id == category_id)
    )
    return Decimal(str(val or 0))


@router.get("/categories", response_model=list[ExpenseCategoryOut])
def list_categories(db: DbDep, user: CurrentUser) -> list[ExpenseCategoryOut]:
    rows = db.scalars(select(ExpenseCategory).where(ExpenseCategory.is_active.is_(True))).all()
    return [
        ExpenseCategoryOut(
            id=c.id,
            name=c.name,
            budget_limit=c.budget_limit,
            is_active=c.is_active,
            spent=category_spent(db, c.id),
        )
        for c in rows
    ]


@router.get("", response_model=list[ExpenseOut])
def list_expenses(
    db: DbDep,
    user: CurrentUser,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> list[ExpenseOut]:
    rows = db.scalars(select(Expense).order_by(Expense.id.desc()).offset(offset).limit(limit)).all()
    out: list[ExpenseOut] = []
    for e in rows:
        cat = db.get(ExpenseCategory, e.category_id)
        out.append(
            ExpenseOut(
                id=e.id,
                category_id=e.category_id,
                category_name=cat.name if cat else None,
                amount=e.amount,
                expense_date=e.expense_date,
                document_ref=e.document_ref,
                department=e.department,
                note=e.note,
                created_by_user_id=e.created_by_user_id,
                created_at=e.created_at,
            )
        )
    return out


@router.post("", response_model=ExpenseOut, status_code=201)
def create_expense(
    body: ExpenseCreate,
    db: DbDep,
    request: Request,
    user: User = Depends(require_roles(UserRole.accounting, UserRole.admin)),
) -> ExpenseOut:
    cat = db.get(ExpenseCategory, body.category_id)
    if not cat or not cat.is_active:
        raise HTTPException(status_code=400, detail="Kategoriya topilmadi")
    expense = Expense(
        category_id=body.category_id,
        amount=body.amount,
        expense_date=body.expense_date,
        document_ref=body.document_ref,
        department=body.department,
        note=body.note,
        created_by_user_id=user.id,
    )
    db.add(expense)
    db.flush()
    write_audit(
        db,
        actor_user_id=user.id,
        action="create",
        entity_type="expense",
        entity_id=str(expense.id),
        details=f"{cat.name}:{body.amount}",
        ip_address=client_ip(request),
    )
    db.commit()
    db.refresh(expense)
    return ExpenseOut(
        id=expense.id,
        category_id=expense.category_id,
        category_name=cat.name,
        amount=expense.amount,
        expense_date=expense.expense_date,
        document_ref=expense.document_ref,
        department=expense.department,
        note=expense.note,
        created_by_user_id=expense.created_by_user_id,
        created_at=expense.created_at,
    )
