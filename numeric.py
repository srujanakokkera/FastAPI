from fastapi import FastAPI,Path,Query
from typing import Annotated

app=FastAPI()

@app.get("/items/{items_id}")

def read_item(item_id:int):
    return {"item_id":item_id}


@app.get("/sruju/{item_id}")
def read_item(
    item_id: int = Path(..., title="The ID of the item", ge=1, le=1000)
):
    return {"item_id": item_id}

@app.get("/users/{age}")
def get_user_by_age(age: int = Path(..., gt=0, lt=120)):
    return {"age": age}

@app.get("/products/{products_id}")
def get_product(products_id: int = Path(..., description="Product ID must be between 1 and 5000", ge=1, le=5000)):
    return {"product_id":products_id}


@app.get("/anno/{item_id}")

def readitems(
    item_id: Annotated[int, Path(title="The ID of the item to get")],
    q: Annotated[str | None, Query(alias="item-query")] = None,
):
    results = {"item_id": item_id}
    if q:
        results.update({"q": q})
    return results