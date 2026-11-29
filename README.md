# security-service

User service owned by the Security team: login, user search and an admin export.

| Endpoint | Purpose |
|---|---|
| `POST /login` | Log a user in |
| `GET /users/search?name=` | Search users by name |
| `GET /admin/export` | Export all users (admin only) |

Infrastructure for the export bucket is in `terraform/storage.tf`.

## Run
```bash
pip install -r requirements.txt
python -m app.db_init
uvicorn app.main:app --reload
pytest
```
