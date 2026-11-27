from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy import select

from app.deps import CurrentUser, DbDep, client_ip, require_roles
from app.models.audit import AuditLog
from app.models.user import User, UserRole
from app.schemas.common import AuditOut, UserCreate, UserOut
from app.security import hash_password
from app.services.audit import write_audit

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/users", response_model=list[UserOut])
def list_users(
    db: DbDep,
    user: User = Depends(require_roles(UserRole.admin)),
) -> list[User]:
    return list(db.scalars(select(User).order_by(User.id)).all())


@router.post("/users", response_model=UserOut, status_code=201)
def create_user(
    body: UserCreate,
    db: DbDep,
    request: Request,
    user: User = Depends(require_roles(UserRole.admin)),
) -> User:
    if db.scalar(select(User).where(User.email == body.email.lower())):
        raise HTTPException(status_code=400, detail="Email band")
    row = User(
        email=body.email.lower(),
        full_name=body.full_name,
        hashed_password=hash_password(body.password),
        role=body.role,
        is_active=True,
    )
    db.add(row)
    db.flush()
    write_audit(
        db,
        actor_user_id=user.id,
        action="create",
        entity_type="user",
        entity_id=str(row.id),
        details=body.email,
        ip_address=client_ip(request),
    )
    db.commit()
    db.refresh(row)
    return row


@router.get("/audit", response_model=list[AuditOut])
def list_audit(
    db: DbDep,
    user: CurrentUser,
    limit: int = 100,
) -> list[AuditLog]:
    # Executive and admin can read audit
    if user.role not in {UserRole.admin, UserRole.executive}:
        raise HTTPException(status_code=403, detail="Forbidden")
    return list(db.scalars(select(AuditLog).order_by(AuditLog.id.desc()).limit(limit)).all())
