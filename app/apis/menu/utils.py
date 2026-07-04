import base64
import ipaddress
import socket
from urllib.parse import urlparse

import requests
from apis.menu import schemas
from db.models import MenuItem, OrderItem
from fastapi import HTTPException

# Cap the fetched image size to avoid resource exhaustion.
_MAX_IMAGE_BYTES = 5 * 1024 * 1024


def _is_public_host(host: str) -> bool:
    """Return True only if every resolved address for host is a public IP.

    Blocks SSRF to loopback/private/link-local/reserved ranges and to hosts
    that resolve to internal addresses.
    """
    try:
        infos = socket.getaddrinfo(host, None)
    except socket.gaierror:
        return False
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if (
            ip.is_private
            or ip.is_loopback
            or ip.is_link_local
            or ip.is_reserved
            or ip.is_multicast
            or ip.is_unspecified
        ):
            return False
    return True


def _image_url_to_base64(image_url: str):
    # SSRF defense: only allow https to a public host, keep TLS verification on,
    # disable redirects (so a public URL cannot bounce to an internal one), and
    # enforce a timeout + size cap.
    parsed = urlparse(image_url)
    if parsed.scheme != "https" or not parsed.hostname:
        raise HTTPException(status_code=400, detail="Invalid image URL")
    if not _is_public_host(parsed.hostname):
        raise HTTPException(status_code=400, detail="Image URL host is not allowed")

    response = requests.get(
        image_url,
        stream=True,
        timeout=5,
        verify=True,
        allow_redirects=False,
    )
    response.raise_for_status()

    content = response.raw.read(_MAX_IMAGE_BYTES + 1, decode_content=True)
    if len(content) > _MAX_IMAGE_BYTES:
        raise HTTPException(status_code=400, detail="Image too large")

    encoded_image = base64.b64encode(content).decode()

    return encoded_image


def create_menu_item(
    db,
    menu_item: schemas.MenuItemCreate,
):
    menu_item_dict = menu_item.dict()
    image_url = menu_item_dict.pop("image_url", None)
    db_item = MenuItem(**menu_item_dict)

    if image_url:
        db_item.image_base64 = _image_url_to_base64(image_url)

    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    return db_item


def update_menu_item(
    db,
    item_id: int,
    menu_item: schemas.MenuItemCreate,
):
    db_item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")

    menu_item_dict = menu_item.dict()
    image_url = menu_item_dict.pop("image_url", None)

    for key, value in menu_item_dict.items():
        setattr(db_item, key, value)

    if image_url:
        db_item.image_base64 = _image_url_to_base64(image_url)

    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def delete_menu_item(db, item_id: int):
    existing_order_item = (
        db.query(OrderItem).filter(OrderItem.menu_item_id == item_id).first()
    )
    if existing_order_item is not None:
        raise HTTPException(
            status_code=409,
            detail="You can not delete this menu item, it is associated with existing orders.",
        )

    db_item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if db_item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")

    db.delete(db_item)
    db.commit()
