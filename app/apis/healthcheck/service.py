from fastapi import APIRouter

router = APIRouter()


@router.get("/healthcheck")
def healthcheck():
    # Do not advertise the framework/version (information exposure).
    return {"ok": True}
