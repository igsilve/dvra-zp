import logging

from apis.auth.utils import RolesBasedAuthChecker, get_current_user, update_user
from apis.users.schemas import UserRoleUpdate
from db import models
from db.models import UserRole
from db.session import get_db
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing_extensions import Annotated

router = APIRouter()
audit_logger = logging.getLogger("audit")


@router.put("/users/update_role", response_model=UserRoleUpdate)
async def update_user_role(
    user: UserRoleUpdate,
    current_user: Annotated[models.User, Depends(get_current_user)],
    db: Session = Depends(get_db),
    # Role management is a privileged operation: only Chef may change roles.
    # This prevents any authenticated user from escalating others' privileges.
    auth=Depends(RolesBasedAuthChecker([UserRole.CHEF])),
):
    db_user = update_user(db, user.username, user)
    # Audit the privileged role change (who changed whom to what).
    audit_logger.info(
        "role_change actor=%s target=%s new_role=%s",
        current_user.username,
        user.username,
        getattr(user, "role", None),
    )
    return db_user
