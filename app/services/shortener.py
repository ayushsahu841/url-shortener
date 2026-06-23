from sqlalchemy.orm import Session

from app.models import URL
from app.utils.base62 import encode
from app.cache import redis_client

CACHE_EXPIRY = 3600


def get_url(short_code: str, db: Session):
    """
    Retrieve URL object from PostgreSQL.
    """
    return (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )


def create_short_url(
    original_url: str,
    custom_code: str | None,
    db: Session
):
    """
    Create a new shortened URL.
    Supports custom aliases and automatic Base62 encoding.
    """

    # Custom alias
    if custom_code:

        existing = get_url(custom_code, db)

        if existing:
            return None

        new_url = URL(
            original_url=original_url,
            short_code=custom_code
        )

        db.add(new_url)
        db.commit()
        db.refresh(new_url)

        return new_url

    # Automatic short code generation
    new_url = URL(
        original_url=original_url,
        short_code=""
    )

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    new_url.short_code = encode(new_url.id)

    db.commit()
    db.refresh(new_url)

    return new_url


def get_original_url(short_code: str, db: Session):
    """
    Retrieve original URL from Redis cache or PostgreSQL.
    Increment click count and cache the URL.
    """

    # Check Redis first
    cached_url = redis_client.get(short_code)

    if cached_url:

        url = get_url(short_code, db)

        if url:
            url.click_count += 1
            db.commit()

            # overwrite with cached URL
            url.original_url = cached_url

        return url

    # Cache miss → query PostgreSQL
    url = get_url(short_code, db)

    if url:

        url.click_count += 1

        redis_client.set(
            short_code,
            url.original_url,
            ex=CACHE_EXPIRY
        )

        db.commit()

    return url


def get_stats(short_code: str, db: Session):
    """
    Return statistics for a short URL.
    """

    return get_url(short_code, db)