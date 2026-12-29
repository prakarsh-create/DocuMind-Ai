import spacy

nlp = spacy.load("en_core_web_sm")


def remove_stopwords(tokens):

    text = " ".join(tokens)

    doc = nlp(text)

    filtered_tokens = [
        token.text for token in doc
        if not token.is_stop
    ]

    return filtered_tokens


if __name__ == "__main__":

    sample_tokens = [
        "Artificial", "Intelligence", "is",
        "a", "part", "of", "Computer", "Science"
    ]

    result = remove_stopwords(sample_tokens)

    print(result)