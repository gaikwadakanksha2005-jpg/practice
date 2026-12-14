from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

class input(BaseModel):
    name : str
    email: EmailStr
    course: str

@app.get("/Health")
def health():
    return{
        "msg":"Everything is Fine"
    }

@app.get("/students")
def read():
    connection = mysql.connector.connect(
            host="localhost",
                user="root",
                password="Sonu@1234",
                database="valueadded"
        )
    print("Database Connected Successfully")
    cursor = connection.cursor(dictionary =True)
    cursor.execute("SELECT * FROM students")
    
    students = cursor.fetchall()
    cursor.close()
    return students


@app.put("/students")
def update():
    connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Sonu@1234",
            database="valueadded"
        )
    print("Database Connected Successfully")
    cursor = connection.cursor(dictionary =True)
    cursor.execute("UPDATE students SET email='akanksha2005@gmail.com' WHERE id=1")
    cursor.execute("SELECT * FROM students")
    
    students = cursor.fetchall()
    cursor.close()
    return students


@app.delete("/students")
def delete():
    connection = mysql.connector.connect(
            host="localhost",
                user="root",
                password="Sonu@1234",
                database="valueadded"
        )
    print("Database Connected Successfully")
    cursor = connection.cursor(dictionary =True)
    cursor.execute("DELETE FROM students WHERE id=5")
    connection.commit()
    cursor.execute("SELECT * FROM students")
    
    students = cursor.fetchall()
    cursor.close()
    return students