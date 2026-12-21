import re
from collections import Counter

def compter_mots(texte : str) -> int:
    mots = texte.split()
    return(len(mots))

def decouper_phrases(texte : str) -> list[str] :
    morceaux = re.split(r'[.!?]+',texte)
    return [m.strip() for m in morceaux if m.strip()]

def compter_phrases(texte : str) -> int :
    return(len(decouper_phrases(texte)))

def phrases_trop_longues(texte : str, limite: int = 25) -> list[str] :
    return [ p for p in decouper_phrases(texte) if compter_mots(p) > limite]

def mots_repetes(texte: str, minimum: int = 2) -> dict[str,int]:
    mots = re.findall(r"\w+", texte.lower())
    compteur = Counter(mots)
    return {mot: n for mot, n in compteur.items() if n>=minimum}


