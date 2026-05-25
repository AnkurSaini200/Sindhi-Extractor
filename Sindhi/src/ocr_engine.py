import pytesseract
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import LANG, PSM, OEM

def run_ocr(image):
    config = f'--oem {OEM} --psm {PSM} -l {LANG}'
    return pytesseract.image_to_string(image, config=config)