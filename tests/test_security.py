import logging
import sqlite3

import pytest
from fastapi.testclient import TestClient

import app.main as main


@pytest.fixture
def client(tmp_path, monkeypatch):
    db = tmp_path / "test.db"
    conn = sqlite3.connect(db)
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
    conn.executemany(
        "INSERT INTO users VALUES (?, ?, ?)",
        [(1, "alice", "alice@example.com"), (2, "bob", "bob@example.com")],
    )
    conn.commit()
    conn.close()
    monkeypatch.setattr(main, "DB_PATH", str(db))
    return TestClient(main.app)


def test_admin_export_requires_api_key(client):
    assert client.get("/admin/export").status_code == 401


def test_search_is_not_injectable(client):
    response = client.get("/users/search", params={"name": "zzz%' OR 1=1 --"})
    assert response.json() == []


def test_password_is_not_logged(client, caplog):
    with caplog.at_level(logging.INFO):
        client.post("/login", json={"username": "alice", "password": "s3cret-pass"})
    assert "s3cret-pass" not in caplog.text
