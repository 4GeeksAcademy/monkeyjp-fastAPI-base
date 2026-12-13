from fastapi import FastAPI

app = FastAPI(title="Monster API")


@app.get("/")
def home():
    return {"message": "Welcome to Monster API"}