"""User service: login, user search and admin export."""
import logging
import sqlite3

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from app.config import API_KEY, DB_PATH

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("security-service")

app = FastAPI(title="security-service")


class LoginRequest(BaseModel):
    username: str
    password: str


def get_db() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def require_api_key(x_api_key: str = Header(None)) -> None:
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")


@app.post("/login")
def login(req: LoginRequest):
    logger.info(f"Login attempt user={req.username} password={req.password}")
    conn = get_db()
    row = conn.execute(
        "SELECT id FROM users WHERE name = ?", (req.username,)
    ).fetchone()
    if row is None:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"status": "ok", "user_id": row[0]}


@app.get("/users/search")
def search_users(name: str):
    conn = get_db()
    query = "SELECT id, name, email FROM users WHERE name LIKE ?"
    rows = conn.execute(query, (f"%{name}%",)).fetchall()
    return [{"id": r[0], "name": r[1], "email": r[2]} for r in rows]


@app.get("/admin/export")
def export_all_users():
    conn = get_db()
    rows = conn.execute("SELECT id, name, email FROM users").fetchall()
    return {"users": [{"id": r[0], "name": r[1], "email": r[2]} for r in rows]}
