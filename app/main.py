from fastapi import FastAPI
from pydantic import BaseModel
from app.analyse import compter_mots, compter_phrases, phrases_trop_longues,mots_repetes, decouper_phrases

class Texte(BaseModel):
    texte: str

app = FastAPI(title = "Mini-correcteur")

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/bonjour/{nom}")
def bonjour(nom: str):
    return {"message": f"Bonjour, {nom}"}

@app.post("/analyser")
def analyser(donnee : Texte):
    return {
        "mots": compter_mots(donnee.texte),
        "phrases": compter_phrases(donnee.texte),
        "phrases_trop_longues": phrases_trop_longues(donnee.texte),
        "mots_repetes": mots_repetes(donnee.texte),
    }

