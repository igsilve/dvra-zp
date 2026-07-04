from apis.auth.utils import get_current_user
from apis.orders import schemas
from db.models import Order, User, UserRole
from db.session import get_db
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing_extensions import Annotated

router = APIRouter()


@router.get("/orders/{order_id}", response_model=schemas.Order)
def get_order(
    order_id: int,
    current_user: Annotated[User, Depends(get_current_user)],
    db: Session = Depends(get_db),
):
    # Object-level authorization: scope the query to the caller's own orders so
    # a customer cannot read another user's order by guessing its id (IDOR/BOLA).
    # Privileged staff (Employee/Chef) may read any order.
    query = db.query(Order).filter(Order.id == order_id)
    if current_user.role == UserRole.CUSTOMER:
        query = query.filter(Order.user_id == current_user.id)
    db_order = query.first()
    if db_order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order
