import platform

from fastapi import APIRouter, status

router = APIRouter()


@router.get("/debug", status_code=status.HTTP_200_OK)
def get_debug_info_service():
    # Never expose environment variables (secrets), sys.path, filesystem
    # listings, or host resource metrics. Return only minimal, non-sensitive
    # information. This route is additionally gated to non-production
    # environments in apis/router.py.
    return {
        "os_info": {
            "system": platform.system(),
        }
    }
