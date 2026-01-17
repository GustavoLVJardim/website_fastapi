from fastapi import FastAPI

app = FastAPI()

posts: list[dict] = [
    {"id": 0, "title": "Python", "content": "Python is a programming language that lets you work quickly and integrate systems more effectively."},
    {"id": 1, "title": "FastAPI", "content": "FastAPI is a modern, fast (high-performance), web framework for building APIs with Python 3.6+."},
    {"id": 2, "title": "Pydantic", "content": "Pydantic is a data validation and settings management library."},
]

@app.get("/")
def home():
    return {"message": "Hello World"}


@app.get("/posts")
def get_posts():
    return {"data": posts}

@app.get("/posts/{id}")
def get_post_by_id(id: int):
    for post in posts:  
        if id == post["id"]:
            return {"data": posts[id]}        
    return {"error message": "post not found"}
    