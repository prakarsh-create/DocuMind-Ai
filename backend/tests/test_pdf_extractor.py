from document_processing.pdf_extractor import extract_text_from_pdf


pdf_path = r"C:\Users\ASUS\OneDrive\Desktop\Projects\DocuMind\backend\data\raw\ilovepdf_merged (2).pdf"

try:

    extracted_text = extract_text_from_pdf(pdf_path)

    print("\nExtraction Successful!")

    print("\nExtracted Text:")
    print(extracted_text)

except Exception as e:

    print(f"Extraction Failed: {e}")