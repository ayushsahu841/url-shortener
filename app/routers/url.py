from fastapi import APIRouter, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.database import get_db
from app.schemas import URLRequest
from app.services.shortener import (
    create_short_url,
    get_original_url,
    get_stats
)

router = APIRouter()
BASE_URL = "http://127.0.0.1:8000"

@router.post("/shorten")
def shorten_url(
    request: URLRequest,
    db: Session = Depends(get_db)
):

    url = create_short_url(
        request.original_url,
        request.custom_code,
        db
    )

    if url is None:
        raise HTTPException(
            status_code=400,
            detail="Custom code already exists"
        )


    return {
        "short_url": f"{BASE_URL}/{url.short_code}"
    }


@router.get("/stats/{short_code}")
def stats(
    short_code: str,
    db: Session = Depends(get_db)
):

    url = get_stats(short_code, db)

    if url is None:
        raise HTTPException(
            status_code=404,
            detail="URL not found"
        )

    return {
        "original_url": url.original_url,
        "short_code": url.short_code,
        "click_count": url.click_count,
        "created_at": url.created_at
    }

@router.get("/{short_code}")
def redirect_to_original(
    short_code: str,
    db: Session = Depends(get_db)
):

    url = get_original_url(
        short_code,
        db
    )

    if url is None:
        raise HTTPException(
            status_code=404,
            detail="URL not found"
        )

    return RedirectResponse(
        url=url.original_url,
        status_code=301
    )