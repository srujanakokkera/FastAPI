from fastapi import FastAPI, Query, Depends
from pydantic import BaseModel, Field
from typing import Annotated, Literal

app=FastAPI()

class FilterParams(BaseModel):
    category: str
    min_price: float
    max_price: float

def filter_query(
    category: str,
    min_price: float,
    max_price: float
):
    return FilterParams(
        category=category,
        min_price=min_price,
        max_price=max_price
    )

class FilterParams(BaseModel):
    limit: int = Field(100, gt=0, le=100)
    offset: int = Field(0, ge=0)
    order_by: Literal["created_at", "updated_at"] = "created_at"
    tags: list[str] = []


@app.get("/products/")
def read_products(category: str = Query(...), price: str = Query(None)):
    return {"category": category, "price": price}

@app.get("/items/")
def read_item(name : str, price : float):
    return {"name":name,"price":price}

@app.get("/search/")
def search_items(
    name: str = Query(..., min_length=3, max_length=50),
    in_stock: bool = Query(default=True)
):
    return {"name": name, "in_stock": in_stock}

@app.get("/prod/")
def get_products(filters: FilterParams = Depends(filter_query)):
    return {"filters": filters}
    
@app.get("/item/")
async def read_items(filter_query: Annotated[FilterParams, Query()]):
    return filter_query