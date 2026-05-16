import cv2
import pytesseract
import base64
import numpy as np

# Uncomment and adjust the path below if on Windows and Tesseract isn't in PATH
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def process_image(image_path):
    """
    Reads an image, processes it for OCR, extracts text, 
    and returns the text along with the processed image as a base64 string.
    """
    img = cv2.imread(image_path)
    if img is None:
        return {"error": "Could not read image."}

    # Preprocessing to improve OCR accuracy
    # 1. Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # 2. Gaussian Blur to reduce high frequency noise
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # 3. Adaptive Thresholding to binarize image handling shadows
    thresh = cv2.adaptiveThreshold(
        blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
    )

    # Extract text
    try:
        extracted_text = pytesseract.image_to_string(thresh)
    except pytesseract.TesseractNotFoundError:
        extracted_text = "ERROR: Tesseract is not installed or not in PATH.\n\nPlease install Tesseract from https://github.com/UB-Mannheim/tesseract/wiki and set the path in ocr_engine.py."

    # Convert processed image to base64 for web display
    # This avoids saving a second file to the hard drive
    _, buffer = cv2.imencode('.png', thresh)
    processed_base64 = base64.b64encode(buffer).decode('utf-8')

    return {
        "text": extracted_text,
        "processed_image_b64": processed_base64
    }
