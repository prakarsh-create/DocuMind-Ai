from backend.document_processing.pdf_extractor import extract_text_from_pdf
from .cleaning import clean_text
from .tokenization import tokenize_text
from .stopwords import remove_stopwords
from .lemmatization import lemmatize_tokens


def preprocess_text(text):
    cleaned_text=clean_text(text)
    tokens=tokenize_text(cleaned_text)
    filtered_tokens=remove_stopwords(tokens)
    lemmatized_tokens=lemmatize_tokens(filtered_tokens)

    return lemmatized_tokens

def process_pdf(pdf_path):
    extracted_text=extract_text_from_pdf(pdf_path)

    processed_text=preprocess_text(extracted_text)

    return processed_text

if __name__ == "__main__":

    pdf_path = r"C:\Users\ASUS\OneDrive\Desktop\Projects\DocuMind\backend\data\raw\Unit 4  IOT(1).pdf"

    result = process_pdf(pdf_path)

    print("\nProcessed PDF Text:")
    print(result)