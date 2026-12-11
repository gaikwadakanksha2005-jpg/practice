from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector

app = FastAPI()
@app.get("/")
def greet():
    return{
        "result:everything is fine"
    }

class Student(BaseModel):
    name: str
    email: EmailStr
    course: str

@app.post("/insert")
def insert(data: Student):
    connect = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Sonu@1234",
    database="valueadded"
    )

    print("Database Connected Successfully")

    cursor = connect.cursor()

    query = """
    INSERT INTO Students(name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (data.name,data.email,data.course)

    cursor.execute(query, values)  #cursor can manage  query one at a time

    connect.commit() #save changes

    print("Student Added Successfully")

    cursor.close()
    connect.close()

    return {
        "message": "Student added successfully",
        
    }
