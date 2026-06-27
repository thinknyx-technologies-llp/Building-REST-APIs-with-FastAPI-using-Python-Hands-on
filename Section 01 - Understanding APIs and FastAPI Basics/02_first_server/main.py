from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello_message():
    return {"message": "Hello World"}
