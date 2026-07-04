from datetime import datetime

from apis.auth.schemas import NewPasswordData
from apis.auth.utils import update_user_password, verify_password
from db.models import User
from db.session import get_db
from fastapi import APIRouter, Depends, HTTPException, Request, status
from rate_limiting import limiter
from sqlalchemy.orm import Session

ACCESS_TOKEN_EXPIRE_MINUTES = 7 * 24 * 60  # 1 week

router = APIRouter()

# Single generic error for every failure path so the endpoint never leaks
# whether a username exists, whether a reset was initiated, or why validation
# failed (prevents enumeration and code-oracle attacks).
_GENERIC_ERROR = HTTPException(
    status_code=400,
    detail="Invalid or expired reset request",
)


@router.post(
    "/reset-password/new-password",
    status_code=status.HTTP_200_OK,
)
@limiter.limit("5/minute")
def set_new_password(
    request: Request,
    data: NewPasswordData,
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.username == data.username).first()

    # Reject uniformly if the user/code/expiry is invalid, or the code (compared
    # against its stored hash) does not match — always the same generic error.
    if (
        not user
        or not user.reset_password_code
        or not user.reset_password_code_expiry_date
        or datetime.now() > user.reset_password_code_expiry_date
        or not verify_password(data.reset_password_code, user.reset_password_code)
    ):
        # Invalidate the code on a failed verification attempt to cap brute force.
        if user and user.reset_password_code:
            user.reset_password_code = None
            user.reset_password_code_expiry_date = None
            db.add(user)
            db.commit()
        raise _GENERIC_ERROR

    update_user_password(db, user.username, data.new_password)
    # One-time use: clear the code immediately after a successful reset.
    user.reset_password_code = None
    user.reset_password_code_expiry_date = None
    db.add(user)
    db.commit()

    return {"detail": "Password updated successfully!"}
