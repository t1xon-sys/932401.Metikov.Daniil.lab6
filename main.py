import re
import time
from datetime import datetime, timezone
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

BASE_DIR = Path(__file__).resolve().parent
PUBLIC_DIR = BASE_DIR / "public"

app = FastAPI(title="Lab 6 - API")


NAME_RE = re.compile(r"^[A-Za-zА-Яа-яЁё0-9]+$")

GREETINGS = {
    "en": "Hello, {name}!",
    "ru": "Привет, {name}!",
}


def iso_now() -> str:
    """Текущее время в ISO 8601 (UTC), как Date.toISOString() в JS."""
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")



@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    ms = (time.perf_counter() - start) * 1000
    query = f"?{request.url.query}" if request.url.query else ""
    print(f"[{iso_now()}] {request.method} {request.url.path}{query} -> {response.status_code} ({ms:.1f} ms)")
    return response



@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    if exc.status_code == 404:
        return JSONResponse(status_code=404, content={"error": "Not found"})
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})



@app.get("/", include_in_schema=False)
async def index():
    return FileResponse(PUBLIC_DIR / "index.html")


@app.get("/about", include_in_schema=False)
async def about():
    return FileResponse(PUBLIC_DIR / "about.html")



@app.get("/api/status")
async def status():
    return {"status": "ok", "timestamp": iso_now()}



@app.get("/api/greet")
@app.get("/api/greet/")
async def greet_empty():
    return JSONResponse(status_code=400, content={"error": "Invalid name"})


@app.get("/api/greet/{name}")
async def greet(name: str, lang: str = "en"):
  
    name = name.strip()
    if not name or not NAME_RE.fullmatch(name):
        return JSONResponse(status_code=400, content={"error": "Invalid name"})

    lang = lang.lower()
    if lang not in GREETINGS:  
        lang = "en"

    return {
        "message": GREETINGS[lang].format(name=name),
        "timestamp": iso_now(),
        "lang": lang,
    }


app.mount("/", StaticFiles(directory=PUBLIC_DIR), name="public")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=3000, reload=True)
