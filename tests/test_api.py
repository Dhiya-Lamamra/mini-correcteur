from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

    
def test_analyser():
    response = client.post("/analyser", json = {"texte": "Le chat mange. Le chat dort."})
    assert response.status_code == 200
    donnees = response.json()
    assert donnees["mots"] == 6
    assert donnees["phrases"] == 2
    assert donnees["phrases_trop_longues"] == []
    assert donnees["mots_repetes"] == {"le" : 2, "chat" : 2} 

def test_analyser_sans_texte():
    response = client.post("/analyser", json = {})
    assert response.status_code == 422