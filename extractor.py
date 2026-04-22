import spacy
import json
from normalizer import normalize_text
nlp=spacy.load("en_core_web_sm")

def load_skills():
    with open("skills.json") as f:
        return json.load(f)["skills"]


def extract_skills(text):
    skills_list=load_skills()
    text=normalize_text(text)
    doc=nlp(text)

    found=set()

    for token in doc:
        word=token.text
        if word in skills_list:
            found.add(word)

    
    for chunk in doc.noun_chunks:
        phrase=chunk.text.strip()
        if phrase in skills_list:
            found.add(phrase)
    
    for skill in skills_list:
        if skill in text:
            found.add(skill)
    return list(found)