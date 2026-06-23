from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from fastapi.responses import HTMLResponse
from app.database import engine
from app.models import Base
from app.routers.url import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

templates = Jinja2Templates(
    directory="templates"
)

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

app.include_router(router)

@app.get("/")
def home():
    return {"message": "URL Shortener API running"}

@app.get("/stats-page/{short_code}")
def stats_page(
    request: Request,
    short_code: str
):
    return templates.TemplateResponse(
        request=request,
        name="stats.html",
        context={"short_code": short_code}
    )