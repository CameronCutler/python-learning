from fastapi import FastAPI
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True

# Start FastAPI app
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello FastAPI! I love you <3"}

@app.get("/greet/{name}")
def greet(name: str):
    return {"message": f"Hello, {name.capitalize()}!"}

@app.post("/items")
def create_item(item: Item):
    return {
        "message": f"Created item: {item.name}",
        "price_with_tax": round(item.price * 1.1, 2),
        "item": item.model_dump()  # Convert Pydantic model to a plain dict
    }