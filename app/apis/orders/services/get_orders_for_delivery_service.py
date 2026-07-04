from typing import List

from apis.auth.utils import RolesBasedAuthChecker
from apis.orders import schemas
from db.models import Order, UserRole
from db.session import get_db
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

router = APIRouter()

MAX_PAGE_SIZE = 100


@router.get(
    "/delivery/orders",
    response_model=List[schemas.Order],
    include_in_schema=False,
)
def get_orders(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    # This privileged, cross-user listing must be gated by role; previously it
    # was completely unauthenticated and exposed every customer's order.
    auth=Depends(RolesBasedAuthChecker([UserRole.EMPLOYEE, UserRole.CHEF])),
):
    """
    This is a dedicated endpoint for delivery services to integrate with
    the Restaurant. Delivery services can use this endpoint to get a list of
    latest orders with their details.
    """
    # Bound the result-set size to prevent resource exhaustion / bulk exfiltration.
    limit = min(max(limit, 1), MAX_PAGE_SIZE)
    skip = max(skip, 0)
    orders = (
        db.query(Order)
        .order_by(Order.date_ordered.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
    return orders
