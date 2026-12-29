import re

def clean_text(text):

    if not text or not isinstance(text, str):
        return ""

    # Remove extra spaces
    text = re.sub(r'[ \t]+', ' ', text)

    # Remove excessive line breaks
    text = re.sub(r'\n{3,}', '\n\n', text)

    # Remove spaces at line boundaries
    text = "\n".join(line.strip() for line in text.splitlines())

    return text.strip()

if __name__ == "__main__":

    sample_text = """
        ARTIFICIAL     INTELLIGENCE


        AI is a field of Computer Science.

        It    enables machines to learn.
    """

    cleaned = clean_text(sample_text)

    print(cleaned)