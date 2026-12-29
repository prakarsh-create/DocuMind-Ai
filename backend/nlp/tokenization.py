import spacy

nlp = spacy.blank("en")

def tokenize_text(text):
    if not text:
        return []

    doc=nlp(text)

    tokens=[token.text for token in doc]

    return tokens

