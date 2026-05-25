# Sindhi-Extractor

A lightweight OCR pipeline for extracting Sindhi text from PDF documents using Python.  
The project processes PDF pages, performs preprocessing, runs OCR, and generates clean text output.

---

# Project Structure

```text
Sindhi/
├── input/                 # Input PDF files
│   ├── sample_book.pdf
│
├── output/                # Extracted text output
│   └── sample_book.txt
│
├── src/                   # Core OCR modules
│   ├── __init__.py
│   ├── ocr_engine.py
│   ├── preprocessor.py
│   └── postprocessor.py
│
├── temp/                  # Temporary generated files
│
├── config.py              # Project configuration
├── main.py                # Main execution file
├── Requirement.txt        # Dependencies
├── pyproject.toml
├── uv.lock
└── .gitignore
```

---

# Features

- PDF text extraction pipeline
- OCR processing for Sindhi documents
- Image preprocessing for better recognition
- Postprocessing for cleaner output
- Modular Python architecture
- Temporary file handling
- Easy to extend and customize

---

# Installation

Clone the repository:

```bash
git clone git@github.com:AnkurSaini200/Sindhi-Extractor.git
```

Move into the project directory:

```bash
cd Sindhi-Extractor
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate virtual environment:

### Linux / Arch

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r Requirement.txt
```

---

# Usage

Place your PDF files inside:

```text
input/
```

Run the project:

```bash
python main.py
```

Extracted text files will appear inside:

```text
output/
```

---

# Tech Stack

- Python
- OCR
- PDF Processing
- Image Preprocessing

---

# Future Improvements

- GUI support
- Batch PDF processing
- Better Sindhi OCR accuracy
- Language correction pipeline
- API deployment

---

# Author

Made by Ankur Saini 
