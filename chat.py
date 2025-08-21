from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from uuid import UUID, uuid4
from pydantic import BaseModel

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# In-memory storage
students = {}

class Student(BaseModel):
    name: str
    age: int

@app.get("/", response_class=HTMLResponse)
def get_form(request: Request):
    return templates.TemplateResponse("chat.html", {"request": request})

@app.post("/submit", response_class=HTMLResponse)
def submit_form(request: Request, name: str = Form(...), age: int = Form(...)):
    student_id = uuid4()
    students[student_id] = {"name": name, "age": age}
    return templates.TemplateResponse("chat.html", {
        "request": request,
        "message": f"Student registered with ID: {student_id}"
    })

@app.get("/student/{student_id}", response_class=HTMLResponse)
def get_student(request: Request, student_id: UUID):
    student = students.get(student_id)
    if student:
        return templates.TemplateResponse("form.html", {
            "request": request,
            "message": f"Student found: Name: {student['name']}, Age: {student['age']}"
        })
    return templates.TemplateResponse("chat.html", {
        "request": request,
        "message": "Student not found"
    })
