from typing import List

from apis.menu import schemas
from db.models import MenuItem
from db.session import get_db
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

router = APIRouter()

MAX_PAGE_SIZE = 100


@router.get("/menu", response_model=List[schemas.MenuItem])
def get_menu(limit: int = 50, offset: int = 0, db: Session = Depends(get_db)):
    # Enforce a bounded maximum result-set size with validated pagination
    # parameters to prevent unbounded queries / resource exhaustion.
    limit = min(max(limit, 1), MAX_PAGE_SIZE)
    offset = max(offset, 0)
    return db.query(MenuItem).offset(offset).limit(limit).all()
