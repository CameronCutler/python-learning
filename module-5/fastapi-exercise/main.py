from fastapi import FastAPI
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True

# Start FastAPI app
app = FastAPI(
    title="Hello FastAPI",
    version="1.0.0",
    description="A simple FastAPI exercise."
)

@app.get("/")
def welcome():
    return {"message": "Welcome to Hello FastAPI"}

@app.get("/hello")
def say_hello():
    return "Hello FastAPI!"

@app.get("/info")
def get_info():
    return {
        "title": app.title,
        "version": app.version,
        "description": app.description
    }

@app.get("/items")
def list_items():
    return [
        {"id": 1, "name": "Item 1", "price": 10.0, "in_stock": True},
        {"id": 2, "name": "Item 2", "price": 20.0, "in_stock": False},
        {"id": 3, "name": "Item 3", "price": 30.0, "in_stock": True}
    ]

@app.get("/items/{item_id}")
def get_item(item_id: int):
    items = [
        {"id": 1, "name": "Item 1", "price": 10.0, "in_stock": True},
        {"id": 2, "name": "Item 2", "price": 20.0, "in_stock": False},
        {"id": 3, "name": "Item 3", "price": 30.0, "in_stock": True}
    ]
    for item in items:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}