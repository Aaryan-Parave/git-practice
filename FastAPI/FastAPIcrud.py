from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Define Item model
class Item(BaseModel):
    name: str
    price: float


items: dict[int, Item] = {}


@app.post("/item")
async def create_item(item: Item):
    item_id = len(items) + 1
    items[item_id] = item
    return {"id": item_id, "item": item}


@app.get("/items")
async def read_all_items():
    return {"items": items}


@app.get("/items/{item_id}")
async def read_item(item_id: int):
    if item_id not in items:
        return {"error": "Item not found"}
    return {"id": item_id, "item": items[item_id]}

@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    if item_id in items:
        items[item_id] = item
        return {"message": "Item updated", "item": item}
    return {"error": "Item not found"}


@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id in items:
        del items[item_id]
        return {"message": "Item deleted"}
    return {"error": "Item not found"} 