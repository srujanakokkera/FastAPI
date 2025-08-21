from fastapi import FastAPI, Path
from typing import Optional

app = FastAPI()

students={
    1: {
        "name":"sruju",
        "age":23,
        "class":"B.tech 4th year"
    }
}

@app.get("/")
def index():
    return {"name":"First Data"}

#path parameter
@app.get("/get-student/{student_id}")
def get_student(student_id: int = Path(..., description="The ID of the student you want to view",gt=0, lt=3)): #we have to use ... (Ellipsis) instead of None to indicate it’s required.
    return students[student_id]

#Query parameter and combining both path & query parameter
@app.get("/get-by-name/{student_id}")
def get_student(*, student_id:int, name:Optional[str] = None, test : int):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"Data" : "Not Found"}

@app.get("/get_name") #here i have changed the endpoint then only its working 
def get_student(name:str = None):
    for student_id in students:
        if students[student_id]["name"] == name:
            return {"class": students[student_id]["class"]}
    return {"Data" : "Not Found"}

from fastapi import FastAPI
from pydantic import BaseModel


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


app = FastAPI()


@app.post("/items/")
async def create_item(item: Item):
    return item