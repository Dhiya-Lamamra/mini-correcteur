from fastapi import FastAPI

app = FastAPI(title = "Mini-correcteur")

@app.get("/health")
def health():
    return {"status": "ok"}

