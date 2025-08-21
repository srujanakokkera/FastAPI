from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class User(BaseModel):
    name : str
    age : int

class Address(BaseModel):
    city : str
    pincode : int

class UserData(BaseModel):
    user: User
    address: Address

# Student model
class Student(BaseModel):
    name: str
    roll_no: int
    class_name: str

# Marks model
class Marks(BaseModel):
    subject: str
    score: int



@app.post("/submit/")
def submit_data(user : User, address : Address):
    return {"user_info":user, "address_info":address}

@app.post("/submit_alt/")
def submit_alt(data: UserData):
    return data

@app.post("/submit-marks/")
def submit_marks(student: Student, marks: Marks):
    return {
        "student_details": student,
        "marks_details": marks
    }
