import __main__
from os import name
from fastapi import FastAPI, HTTPException, Request, Form, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from typing import List
from datetime import datetime
import uvicorn

from models import UserCreate, UserOut, UserUpdate, PostCreate, PostOut, PostUpdate
from storage import store

app = FastAPI(title="School Blog (simple)")

templates = Jinja2Templates(directory="templates")

def now_iso():
    return datetime.utcnow().isoformat()

@app.on_event("startup")
async def startup():
    await store.load()


@app.post("/api/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate):

    for u in store.users.values():
        if u["email"] == payload.email:
            raise HTTPException(400, "Email already used")
        if u["login"] == payload.login:
            raise HTTPException(400, "Login already used")
    uid = await store.next_user_id()
    user = {
        "id": uid,
        "email": payload.email,
        "login": payload.login,
        "password": payload.password,
        "createdAt": now_iso(),
        "updatedAt": now_iso(),
    }
    store.users[uid] = user
    return user

@app.get("/api/users/{user_id}", response_model=UserOut)
async def get_user(user_id: int):
    u = store.users.get(user_id)
    if not u:
        raise HTTPException(404, "User not found")
    return u

@app.get("/api/users", response_model=List[UserOut])
async def list_users():
    return list(store.users.values())

@app.put("/api/users/{user_id}", response_model=UserOut)
async def update_user(user_id: int, payload: UserUpdate):
    u = store.users.get(user_id)
    if not u:
        raise HTTPException(404, "User not found")
    if payload.email:
        for other in store.users.values():
            if other["id"] != user_id and other["email"] == payload.email:
                raise HTTPException(400, "Email already used")
        u["email"] = payload.email
    if payload.login:
        for other in store.users.values():
            if other["id"] != user_id and other["login"] == payload.login:
                raise HTTPException(400, "Login already used")
        u["login"] = payload.login
    if payload.password:
        u["password"] = payload.password
    u["updatedAt"] = now_iso()
    store.users[user_id] = u
    return u

@app.delete("/api/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int):
    if user_id not in store.users:
        raise HTTPException(404, "User not found")
    
    to_del = [pid for pid, p in store.posts.items() if p["authorId"] == user_id]
    for pid in to_del:
        store.posts.pop(pid, None)
    store.users.pop(user_id)
    return


@app.post("/api/posts", response_model=PostOut, status_code=status.HTTP_201_CREATED)
async def create_post(payload: PostCreate):
    if payload.authorId not in store.users:
        raise HTTPException(400, "authorId does not exist")
    pid = await store.next_post_id()
    post = {
        "id": pid,
        "authorId": payload.authorId,
        "title": payload.title,
        "content": payload.content,
        "createdAt": now_iso(),
        "updatedAt": now_iso(),
    }
    store.posts[pid] = post
    return post

@app.get("/api/posts/{post_id}", response_model=PostOut)
async def get_post(post_id: int):
    p = store.posts.get(post_id)
    if not p:
        raise HTTPException(404, "Post not found")
    return p

@app.get("/api/posts", response_model=List[PostOut])
async def list_posts(authorId: int = None):
    posts = list(store.posts.values())
    if authorId is not None:
        posts = [p for p in posts if p["authorId"] == authorId]
    posts.sort(key=lambda x: x["createdAt"], reverse=True)
    return posts
@app.put("/api/posts/{post_id}", response_model=PostOut)
async def update_post(post_id: int, payload: PostUpdate):
    p = store.posts.get(post_id)
    if not p:
        raise HTTPException(404, "Post not found")
    if payload.title is not None:
        p["title"] = payload.title
    if payload.content is not None:
        p["content"] = payload.content
    p["updatedAt"] = now_iso()
    store.posts[post_id] = p
    return p

@app.delete("/api/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(post_id: int):
    if post_id not in store.posts:
        raise HTTPException(404, "Post not found")
    store.posts.pop(post_id)
    return


@app.post("/admin/save")
async def admin_save():
    await store.save()
    return {"status": "saved"}

@app.post("/admin/load")
async def admin_load():
    await store.load()
    return {"status": "loaded"}


@app.get("/", response_class=HTMLResponse)
async def homepage(request: Request):
    posts = list(store.posts.values())
    posts.sort(key=lambda x: x["createdAt"], reverse=True)
    for p in posts:
        p["_author_login"] = store.users.get(p["authorId"], {}).get("login", "Unknown")
    return templates.TemplateResponse("index.html", {"request": request, "posts": posts})

@app.get("/posts/{post_id}", response_class=HTMLResponse)
async def view_post(request: Request, post_id: int):
    p = store.posts.get(post_id)
    if not p:
        return templates.TemplateResponse("post.html", {"request": request, "post": None, "error": "Post not found"})
    p["_author_login"] = store.users.get(p["authorId"], {}).get("login", "Unknown")
    return templates.TemplateResponse("post.html", {"request": request, "post": p})

@app.get("/posts/create", response_class=HTMLResponse)
async def create_post_page(request: Request):
    users = list(store.users.values())
    return templates.TemplateResponse("create_post.html", {"request": request, "users": users})

@app.post("/posts/create")
async def create_post_form(title: str = Form(...), content: str = Form(...), authorId: int = Form(...)):
    if authorId not in store.users:
        return RedirectResponse(url="/posts/create?error=author", status_code=303)
    pid = await store.next_post_id()
    post = {
        "id": pid,
        "authorId": authorId,
        "title": title,
        "content": content,
        "createdAt": now_iso(),
        "updatedAt": now_iso(),
    }
    store.posts[pid] = post
    return RedirectResponse(url=f"/posts/{pid}", status_code=303)

@app.get("/posts/{post_id}/edit", response_class=HTMLResponse)
async def edit_post_page(request: Request, post_id: int):
    p = store.posts.get(post_id)
    if not p:
        return RedirectResponse(url="/?error=post_not_found", status_code=303)
    users = list(store.users.values())
    return templates.TemplateResponse("edit_post.html", {"request": request, "post": p, "users": users})

@app.post("/posts/{post_id}/edit")
async def edit_post_form(post_id: int, title: str = Form(...), content: str = Form(...)):
    p = store.posts.get(post_id)
    if not p:
        return RedirectResponse(url="/?error=post_not_found", status_code=303)
    p["title"] = title
    p["content"] = content
    p["updatedAt"] = now_iso()
    store.posts[post_id] = p
    return RedirectResponse(url=f"/posts/{post_id}", status_code=303)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)