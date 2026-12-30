import spacy

nlp = spacy.load("en_core_web_sm")

def lemmatize_tokens(tokens):
    text=" ".join(tokens)
    doc=nlp(text)

    lemmatized_tokens=[
        token.lemma_ for token in doc
        if not token.is_space
        if not token.is_space and not token.is_punct
    ]
    return lemmatized_tokens

sample_tokens = [
    "Students", "are", "studying",
    "Machine", "Learning"
]

result = lemmatize_tokens(sample_tokens)

print(result)