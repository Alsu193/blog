import asyncio
import json
from pathlib import Path

_lock = asyncio.Lock()
DATA_FILE = Path("data.json")

class InMemoryStore:
    def __init__(self):
        self.users = {}  # id -> dict
        self.posts = {}  # id -> dict
        self._next_user = 0
        self._next_post = 0

    async def next_user_id(self):
        self._next_user += 1
        return self._next_user

    async def next_post_id(self):
        self._next_post += 1
        return self._next_post

    async def save(self):
        async with _lock:
            data = {
                "users": list(self.users.values()),
                "posts": list(self.posts.values()),
                "_next_user": self._next_user,
                "_next_post": self._next_post,
            }
            DATA_FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False))

    async def load(self):
        if not DATA_FILE.exists():
            return
        async with _lock:
            raw = json.loads(DATA_FILE.read_text())
            self.users = {u["id"]: u for u in raw.get("users", [])}
            self.posts = {p["id"]: p for p in raw.get("posts", [])}
            self._next_user = raw.get("_next_user", 0)
            self._next_post = raw.get("_next_post", 0)

store = InMemoryStore()
