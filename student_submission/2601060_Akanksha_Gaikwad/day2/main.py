@app.post("/register")
def registration(data:CreateStudent):
        connection =mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mysql@123",
        database="vadded"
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

        
        query = "INSERT INTO students(email, psw) VALUES (%s, %s)"

        cursor.execute(query, (data.email, data.psw))

        connection.commit()

        cursor.close()
        connection.close()

        return {"message": "Student registered successfully"}