"""FastAPI application for dev-cli-dashboard."""

from __future__ import annotations

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.config import settings
from app.db import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database on startup."""
    await init_db()
    yield


app = FastAPI(
    title="dev-cli Dashboard",
    description="Unified dashboard for the dev-cli ecosystem",
    version="0.1.0",
    lifespan=lifespan,
)

# Static files
app.mount(
    "/static",
    StaticFiles(directory=str(Path(__file__).parent / "static")),
    name="static",
)

# Templates
templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))


# Product catalog
PRODUCTS = [
    {
        "id": "codequality-rs",
        "name": "codequality-rs",
        "tagline": "Fast code quality analyzer for Python. Built in Rust, 133x faster than alternatives.",
        "install": "pipx install codequality-rs",
        "pypi": "https://pypi.org/project/codequality-rs/",
        "github": "https://github.com/morata43-png/codequality-rs",
        "category": "Linter",
        "free": True,
    },
    {
        "id": "codecrawler-rs",
        "name": "codecrawler-rs",
        "tagline": "Lightning-fast code search. BM25 relevance ranking, ripgrep-like speed.",
        "install": "pipx install codecrawler-rs",
        "pypi": "https://pypi.org/project/codecrawler-rs/",
        "github": "https://github.com/morata43-png/codecrawler-rs",
        "category": "Search",
        "free": True,
    },
    {
        "id": "pydox",
        "name": "pydox",
        "tagline": "Python documentation generator. Google/NumPy/Sphinx docstring support.",
        "install": "pipx install pydox",
        "pypi": "https://pypi.org/project/pydox/",
        "github": "https://github.com/morata43-png/pydox",
        "category": "Documentation",
        "free": True,
    },
    {
        "id": "transcribeai",
        "name": "transcribeai",
        "tagline": "Whisper-based audio transcription. 100% local, no API costs.",
        "install": "pipx install transcribeai",
        "pypi": "https://pypi.org/project/transcribeai/",
        "github": "https://github.com/morata43-png/transcribeai",
        "category": "Audio",
        "free": True,
    },
    {
        "id": "localink",
        "name": "localink",
        "tagline": "Local-first bookmark manager. SQLite-backed, CLI + browser extension.",
        "install": "pipx install localink",
        "pypi": "https://pypi.org/project/localink/",
        "github": "https://github.com/morata43-png/localink",
        "category": "Productivity",
        "free": True,
    },
]


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Landing page with all 5 products."""
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "products": PRODUCTS,
        },
    )


@app.get("/products/{product_id}", response_class=HTMLResponse)
async def product_detail(request: Request, product_id: str):
    """Individual product detail page."""
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        return HTMLResponse("Product not found", status_code=404)

    related = [p for p in PRODUCTS if p["id"] != product_id and p["category"] != product["category"]]
    return templates.TemplateResponse(
        "product.html",
        {
            "request": request,
            "product": product,
            "related": related[:2],
        },
    )


@app.get("/pricing")
async def pricing(request: Request):
    """Pricing page."""
    return templates.TemplateResponse(
        "pricing.html",
        {
            "request": request,
            "products": PRODUCTS,
        },
    )


@app.get("/signup")
async def signup(request: Request):
    """Email signup form."""
    return templates.TemplateResponse("signup.html", {"request": request})


@app.post("/api/signup")
async def api_signup(email: str):
    """Store email signup."""
    # TODO: store in database
    return {"status": "ok", "email": email}


def run():
    """Run the dashboard server."""
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload,
    )


if __name__ == "__main__":
    run()
