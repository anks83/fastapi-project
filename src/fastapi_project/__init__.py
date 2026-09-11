from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI()

posts: list[dict] = [{"title": "Learning FastAPI"}, {"title": "FastAPI is very good"}]


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home():
    return "<h1>Hello, I am Learning FastAPI!</h1>"


@app.get("/api/posts")
def get_posts():
    return {"posts": posts}


# User Route
# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     return {"user_id": user_id}


# Query Params
@app.get("/users")
def get_users(name: str = None):
    return {"name": name}


# default values
# @app.get("/products")
# def get_products(limit: int = 10):
#     return {"limit": limit}


# multiple query params
@app.get("/products")
def get_products(name: str, price: int = 1000):
    return {"name": name, "price": price}


# POST Method


# class User(BaseModel):
#     name: str
#     age: int = 18


# @app.post("/create-user")
# def create_user(user: User):
#     return {"message": "User Created", "data": user}


class Address(BaseModel):
    city: str
    pincode: int


class User(BaseModel):
    name: str
    age: int
    address: Address


@app.post("/create_user")
def create_user(user: User):
    return user
