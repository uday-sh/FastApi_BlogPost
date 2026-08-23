from fastapi import FastAPI, Request, HTTPException , status
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

posts: list[dict] = [
    {
        "id": 1,
        "author": "Corey Schafer",
        "title": "FastAPI is Awesome",
        "content": "This framework is great for building APIs.",
        "date_posted": "April 20, 2025"
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great",
        "content": "Python is a great programming language.",
        "date_posted": "April 21, 2025"
    },
    {
        "id": 3,
        "author": "John Smith",
        "title": "Learning FastAPI",
        "content": "FastAPI makes building APIs simple.",
        "date_posted": "April 22, 2025"
    },
    {
        "id": 4,
        "author": "Alex Brown",
        "title": "Python Lists and Dictionaries",
        "content": "Lists and dictionaries are important Python data structures.",
        "date_posted": "April 23, 2025"
    },
    {
        "id": 5,
        "author": "Sarah Wilson",
        "title": "Backend Development",
        "content": "Python is commonly used for backend development.",
        "date_posted": "April 24, 2025"
    }
]


@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"posts": posts, "title": "Home"}
    )




@app.get("/api/posts", include_in_schema=False)
def get_posts():
    return posts

@app.get("/posts/{post_id}", include_in_schema=False)
def get_page(request: Request, post_id: int):
    for post in posts:
        if post["id"] == post_id:
            title = post["title"][:50]
            return templates.TemplateResponse(
                request,
                "post.html",
                {"post": post, "title": title}
            )
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")