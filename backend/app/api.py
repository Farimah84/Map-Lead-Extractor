from fastapi import APIRouter
from .models import SearchRequest

router = APIRouter()


@router.post("/search")
def search(request: SearchRequest):

    return {
        "message": "Request received",
        "data": request
    }