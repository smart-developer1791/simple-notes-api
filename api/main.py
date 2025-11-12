from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from api.db import add_note, get_notes
import os

# Initialize FastAPI app
app = FastAPI(title="Simple Notes API")

# --- Rate Limiter (basic anti-bot & anti-spam protection) ---
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(429, _rate_limit_exceeded_handler)

# --- Template configuration ---
BASE_DIR = os.path.dirname(__file__)
TEMPLATES_DIR = os.path.join(BASE_DIR, "../templates")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

# --- Routes ---
@app.get("/", response_class=HTMLResponse)
@limiter.limit("10/minute")
async def home(request: Request, tag: str = None):
    """
    Display all notes on the homepage.
    If a tag is provided, filter notes containing that tag.
    """
    notes = get_notes()
    if tag:
        notes = [n for n in notes if tag.lower() in (n[3] or "").lower()]
    return templates.TemplateResponse("index.html", {
        "request": request,
        "notes": notes,
        "tag_filter": tag or ""
    })

@app.post("/add")
@limiter.limit("5/minute")
async def add_note_endpoint(
    request: Request,
    title: str = Form(...),
    content: str = Form(...),
    tags: str = Form("")
):
    """
    Add a new note through the form.
    Redirects back to the homepage after submission.
    """
    add_note(title, content, tags)
    return RedirectResponse("/", status_code=303)
