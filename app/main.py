from fastapi import FastAPI

app = FastAPI(title="Product API")


@app.get("/")
def home():
    return {"message": "API funcionando"}