"""FastAPI app: serves static landing + future auth endpoints.

v0.2.0: Now serves pre-built static landing page + email signup endpoint.
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
import os

app = FastAPI(
    title="dev-cli Dashboard",
    description="Unified dashboard for the dev-cli ecosystem",
    version="0.2.0",
)

# Serve static landing page (pre-built via build.py)
STATIC_DIR = Path(__file__).parent / "static"
if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Serve dist/ as the main landing
DIST_DIR = Path(__file__).parent.parent / "dist"


@app.get("/")
async def index():
    """Serve the pre-built landing page."""
    index_path = DIST_DIR / "index.html"
    if index_path.exists():
        return FileResponse(index_path)
    # Fallback to templates if dist doesn't exist
    template_path = Path(__file__).parent / "templates" / "index.html"
    if template_path.exists():
        return FileResponse(template_path)
    return {"error": "Landing page not found. Run build.py to generate it."}


@app.get("/api/signup")
async def signup(email: str):
    """Email signup endpoint. TODO: store in DB."""
    # TODO: validate email, store in DB, send confirmation
    return {
        "status": "ok",
        "email": email,
        "message": "Thanks! We'll email you when we launch the Pro tier.",
    }


@app.get("/api/health")
async def health():
    """Healthcheck endpoint."""
    return {"status": "ok", "version": "0.2.0"}


def run():
    """Run the dashboard server."""
    import uvicorn

    host = os.environ.get("DEVCLI_HOST", "0.0.0.0")
    port = int(os.environ.get("DEVCLI_PORT", "8000"))
    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    run()
