# M1 – Document Extraction Engine

**M1 is the first module of DocuMind AI, responsible for extracting machine-readable text from PDF documents using traditional PDF text extraction and Optical Character Recognition (OCR).**

---

## 1. Introduction

M1 is a Python-based Document Extraction Engine designed to extract text from PDF documents.

PDF documents generally contain content in three different formats:

### Types of PDFs

**1. Digital PDF**

A Digital PDF is a type of PDF in which text is selectable and can be copied.

We use **PyMuPDF**, a Python library, to extract digital text directly from PDF documents.

**2. Scanned PDF**

A Scanned PDF is a type of PDF in which pages are stored as images rather than machine-readable text. Therefore, text cannot be directly extracted using PyMuPDF's standard text extraction functionality.

To solve this problem, we use **Tesseract OCR**, which recognizes text present inside images and converts it into machine-readable text.

**3. Hybrid PDF**

A Hybrid PDF contains a combination of digitally generated text and scanned image-based content.

Such documents require both traditional text extraction and OCR techniques to retrieve their available text.

---

## 2. Problem Statement

Extracting text from PDF documents is not always straightforward.

Digital PDFs contain selectable text that can be extracted using traditional PDF processing libraries. However, scanned PDFs contain images of text, making direct text extraction impossible.

This creates a challenge when building document-processing applications that need to support different PDF formats.

### Our Approach

M1 combines two technologies:

- **PyMuPDF:** For extracting digitally available text.
- **Tesseract OCR:** For recognizing text from scanned PDF pages.

The objective is to convert PDF content into machine-readable text that can be processed by subsequent modules of DocuMind AI.

---

## 3. Technologies Used

| Technology | Description | Purpose |
|---|---|---|
| Python | Programming language | Core development |
| PyMuPDF | Python PDF processing library | Digital text extraction |
| Pytesseract | Python wrapper for Tesseract | OCR integration |
| Tesseract OCR | Optical Character Recognition engine | Extracting text from images |
| Pillow | Python imaging library | Image handling |

---

## 4. System Architecture

M1 follows a PDF-to-text extraction workflow.

### Workflow

```text
             PDF DOCUMENT
                   |
                   |
             Open PDF File
                PyMuPDF
                   |
                   |
          Extract Text from Page
                   |
                   |
           Is Text Available?
              /         \
            YES          NO
             |            |
             |        Convert Page
             |         into Image
             |            |
             |        Tesseract OCR
             |            |
             |       Recognized Text
             |            |
             +------------+
                   |
                   |
            Extracted Text
                   |
                   |
             M1 Output
```

### Working Process

**Step 1: PDF Input**

The system receives a PDF document as input.

**Step 2: PDF Processing**

PyMuPDF opens the PDF and provides access to its individual pages.

**Step 3: Digital Text Extraction**

The system attempts to extract machine-readable text from the PDF pages.

**Step 4: OCR Processing**

When a page does not contain extractable text, its content can be converted into an image and passed to Tesseract OCR.

**Step 5: Text Recognition**

Tesseract OCR analyzes the image and recognizes the text present on the page.

**Step 6: Final Output**

The extracted text is collected and prepared for subsequent DocuMind modules.

---

## 5. Project Structure

```text
DocuMind-Ai/
│
├── backend/
│   ├── data/
│   │   ├── raw/
│   │   └── processed/
│   │
│   ├── src/
│   │
│   ├── venv/
│   │
│   └── README.md
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## 6. Installation and Setup

### Prerequisites

Before running M1, ensure that the following are installed:

- Python 3.x
- Tesseract OCR
- pip

### Step 1: Clone the Repository

```bash
git clone https://github.com/prakarsh-create/DocuMind-Ai.git
```

### Step 2: Navigate to Backend

```bash
cd DocuMind-Ai/backend
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r ../requirements.txt
```

---

## 7. Tesseract OCR Configuration

Tesseract OCR is an external OCR engine that must be installed separately.

After installation, configure its executable path using Pytesseract.

Example for Windows:

```python
import pytesseract

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)
```

This allows Python to communicate with the installed Tesseract OCR engine.

---

## 8. Output

The primary output of M1 is extracted machine-readable text from PDF documents.

For example:

**Input:** A scanned PDF containing the following text:

```text
Artificial Intelligence is transforming
the way machines process information.
```

**Output:**

```text
Artificial Intelligence is transforming
the way machines process information.
```

The extracted text can subsequently be passed to NLP components for further processing.

---

## 9. Current Limitations

The current document extraction approach has some limitations:

- OCR accuracy depends on the quality and resolution of scanned documents.
- Blurry or distorted images may result in incorrect text recognition.
- Complex document layouts may affect extraction quality.
- Tables and structured content may require additional processing.
- Handwritten text recognition is not guaranteed.

---

## 10. Future Improvements

Possible improvements for M1 include:

- Better OCR accuracy.
- Support for multiple languages.
- Improved table extraction.
- Document layout preservation.
- Image preprocessing for better OCR results.
- Optimized processing for large PDF documents.

---

## 11. Role in DocuMind AI

M1 is the foundation of the DocuMind AI document-processing pipeline.

Its responsibility is to convert PDF documents into machine-readable text.

The extracted text will be used by subsequent modules for NLP processing and document understanding.

**M1 – Turning PDF documents into machine-readable text.**