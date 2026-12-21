import re

def compter_mots(texte : str) -> int:
    mots = texte.split()
    return(len(mots))

def compter_phrases(texte : str) -> int :
    morceaux = re.split(r'[.!?]+',texte)
    phrases = [m for m in morceaux if m.strip()]
    return(len(phrases) )