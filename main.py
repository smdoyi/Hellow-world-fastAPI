from fastapi import FastAPI

# Create an instance of the FastAPI application
app = FastAPI()

# Using the GET method
@app.get("/")
def read_root():
    return {"message": "Hello, World!, I will be pushing you to github"
    ""}