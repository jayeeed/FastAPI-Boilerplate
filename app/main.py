from fastapi import FastAPI

app = FastAPI(title="FastAPI Boilerplate")

@app.get("/")
def read_root():
    return {"message": "FastAPI Boilerplate"}
