from pydantic import BaseModel
from datetime import datetime


class URLRequest(BaseModel):
    original_url: str
    custom_code: str | None = None


class URLResponse(BaseModel):
    short_url: str


class StatsResponse(BaseModel):
    original_url: str
    short_code: str
    click_count: int
    created_at: datetime