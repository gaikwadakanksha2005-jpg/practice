
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class calcinput(BaseModel):
    a:int
    b:int

@app.post("/")
def home():
    return {"Welcome to FastAPI"}


@app.post("/health")
def health():
    return {"Application is running"}


@app.post("/add")
def add(data:calcinput):
    return {"addition": data.a + data.b}


@app.post("/mul")
def mul(data:calcinput):
    return {"multiplication": data.a * data.b}


@app.post("/sub")
def mul(data:calcinput):
    return {"Substraction": data.a - data.b}


@app.post("/div")
def mul(data:calcinput):
    return {"Division":data.a // data.b}

