from fastapi import FastAPI

app = FastAPI(title="My new social network")


@app.get("/")
def root():
    return {"message": "Welcome to new social network!"}