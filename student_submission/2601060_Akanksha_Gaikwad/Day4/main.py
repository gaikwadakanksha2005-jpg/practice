from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector
    
class CreateStudent(BaseModel):
       name:str
       email:EmailStr
       course:str
       pwd:str 
app=FastAPI()

@app.post("/registration")
def registration(data:CreateStudent):
        connection =mysql.connector.connect(
            host="localhost",
            user="root",
            password="Sonu@1234",
            database="valueadded"
        )
        print("Database connected Successfully")
        cursor = connection.cursor()

        
        cursor.execute(
            "SELECT * FROM students WHERE email = %s",
            (data.email,)
        )

        student = cursor.fetchone()

        if student:
            cursor.close()
            connection.close()
            return {"message": "Student already exists"}

        
        query = "INSERT INTO students(name,email,course, pwd) VALUES (%s, %s,%s,%s)"

        cursor.execute(query, (data.name ,data.email,data.course, data.pwd))

        connection.commit()

        cursor.close()
        connection.close()

        return {"message": "Student registered successfully"}


@app.post("/login")
def login(data: CreateStudent):

    connection = mysql.connector.connect(
        host="localhost",
                    user="root",
                    password="Sonu@1234",
                    database="valueadded"
    )

    print("Database connected Successfully")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE email = %s AND pwd = %s",
        (data.email, data.pwd)
    )

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    if student:
        return {"message": "Student login successfully"}

    else:
        return {"message": "Invalid email or password"}
