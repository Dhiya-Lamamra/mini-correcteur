from app.analyse import compter_mots

def test_trois_mots():
    assert compter_mots("Bonjour le monde") == 3

def test_vide_mots():
    assert compter_mots("") == 0

def test_espaces_multiples():
    assert compter_mots("Bonjour   le   monde") == 3


