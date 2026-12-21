from app.analyse import compter_mots, compter_phrases, phrases_trop_longues,decouper_phrases,mots_repetes

def test_trois_mots():
    assert compter_mots("Bonjour le monde") == 3

def test_vide_mots():
    assert compter_mots("") == 0

def test_espaces_multiples():
    assert compter_mots("Bonjour   le   monde") == 3

def test_trois_phrases():
    assert compter_phrases("Bonjour le monde. Comment cava? Bien!") == 3

def test_points_multiples_phrases():
    assert compter_phrases("Bonjour le monde... Comment cava?? Bien!!") == 3

def test_phrases_vide():
    assert compter_phrases("") == 0

def test_phrases_sans_points():
    assert compter_phrases("Bonjour le monde") == 1

def test_phrase_longue_detectee():
    texte = "mot " * 26 + "."
    assert len(phrases_trop_longues(texte)) == 1

def test_phrase_courte_non_detectee():
    texte = "mot " * 24 + "."
    assert len(phrases_trop_longues(texte)) == 0

def test_limite_personalisee():
    texte = "mot pour tester la limite."
    assert len(phrases_trop_longues(texte, limite = 4)) == 1

def test_phrases_sans_espaces():
    assert decouper_phrases(" Bonjour le monde. Comment cava?") == ["Bonjour le monde", "Comment cava"]

def test_mots_repetes():
    texte = "Bonjour le monde. Bonjour à tous. Le monde est vaste."
    result = mots_repetes(texte)
    assert result == {"bonjour": 2, "le": 2, "monde": 2}

def test_aucun_mots_repetes():
    assert mots_repetes("un deux trois") == {}