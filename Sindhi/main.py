import os, glob
from config import INPUT_DIR, OUTPUT_DIR
from src.pdf_extractor import extract_pages
from src.preprocessor import preprocess
from src.ocr_engine import run_ocr
from src.postprocessor import clean

for pdf in glob.glob(os.path.join(INPUT_DIR, "*.pdf")):
    print(f"Processing: {pdf}")
    pages = extract_pages(pdf)
    full_text = ""

    for page_path in pages:
        processed = preprocess(page_path)
        text = run_ocr(processed)
        full_text += clean(text) + "\n\n"

    # Save output
    name = os.path.splitext(os.path.basename(pdf))[0]
    with open(os.path.join(OUTPUT_DIR, f"{name}.txt"), "w", encoding="utf-8") as f:
        f.write(full_text)
    print(f"Done → output/{name}.txt")