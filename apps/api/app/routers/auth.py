from fastapi import APIRouter, HTTPException, Request, status
from sqlalchemy import select

from app.deps import CurrentUser, DbDep, client_ip
from app.models.user import User
from app.schemas.common import LoginIn, TokenOut, UserOut
from app.security import create_access_token, verify_password
from app.services.audit import write_audit

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenOut)
def login(body: LoginIn, db: DbDep, request: Request) -> TokenOut:
    user = db.scalar(select(User).where(User.email == body.email.lower()))
    if not user or not verify_password(body.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Email yoki parol xato")
    if not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Foydalanuvchi bloklangan")
    write_audit(
        db,
        actor_user_id=user.id,
        action="login",
        entity_type="user",
        entity_id=str(user.id),
        ip_address=client_ip(request),
    )
    db.commit()
    token = create_access_token(str(user.id), {"role": user.role.value})
    return TokenOut(access_token=token)


@router.get("/me", response_model=UserOut)
def me(user: CurrentUser) -> User:
    return user
