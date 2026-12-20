from fastapi import FastAPI

app = FastAPI(title = "Mini-correcteur")

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/bonjour/{nom}")
def bonjour(nom: str):
    return {"message": f"Bonjour, {nom}"}
