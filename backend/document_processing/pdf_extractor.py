
import pymupdf
import pytesseract
from PIL import Image


# Tesseract Configuration
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text_from_pdf(pdf_path):

    """
    Extract text from both digital and scanned PDFs.

    Args:
        pdf_path (str): Path of the PDF file.

    Returns:
        str: Extracted text from all PDF pages.
    """

    doc = pymupdf.open(pdf_path)

     # Check if PDF is password protected
    if doc.is_encrypted:
            raise ValueError("Password-protected PDF is not supported.")

        # Check empty PDF
    if len(doc) == 0:
            raise ValueError("PDF contains no pages.")

    print("Total Pages:", len(doc))

    extracted_text = ""

    try:
        for page_number, page in enumerate(doc, start=1):

            print(f"Processing Page {page_number}...")

            # Step 1: Try Native Text Extraction
            page_text = page.get_text("text")

            # Step 2: Check if Digital Text Exists
            if page_text.strip():

                print("Digital text detected. Using PyMuPDF.")

            else:

                print("No digital text found. Using OCR...")

                # Convert PDF page into image
                pix = page.get_pixmap(dpi=300)

                # Convert Pixmap into Pillow Image
                image = Image.frombytes(
                    "RGB",
                    [pix.width, pix.height],
                    pix.samples
                )

                # Extract text using Tesseract
                page_text = pytesseract.image_to_string(image)

            # Step 3: Combine Extracted Text
            extracted_text += page_text + "\n"

    finally:
        doc.close()

    return extracted_text

pdf_path=r"C:\Users\ASUS\OneDrive\Desktop\Projects\DocuMind\backend\data\raw\ilovepdf_merged (2).pdf"
text=extract_text_from_pdf(pdf_path)
print(text)