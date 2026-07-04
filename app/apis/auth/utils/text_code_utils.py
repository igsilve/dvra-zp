import secrets
from datetime import datetime, timedelta

from db.models import User
from sqlalchemy.orm import Session

from .utils import get_password_hash, send_code_to_phone_number


def generate_and_send_code_to_user(user: User, db: Session):
    # High-entropy 8-digit one-time code (10^8 space) with a short TTL.
    code = "".join(secrets.choice("0123456789") for _ in range(8))
    # Store only a hash of the code at rest so a DB read cannot reveal it.
    user.reset_password_code = get_password_hash(code)
    user.reset_password_code_expiry_date = datetime.now() + timedelta(minutes=15)
    db.add(user)
    db.commit()

    # The plaintext code is only ever sent out-of-band to the user's phone.
    success = send_code_to_phone_number(user.phone_number, code)
    return success
