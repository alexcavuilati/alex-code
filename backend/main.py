from fastapi import FastAPI

app = FastAPI(title="Bula Clear Services AI Operations")


@app.get("/health")
def health():
    return {"status": "ok"}
