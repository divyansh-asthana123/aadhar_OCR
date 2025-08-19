import cv2
import easyocr
import re
import imageio.v2 as imageio
import numpy as np

reader = easyocr.Reader(['en'])

def preProcessor(image):
    # THIS IS TO CONVERT IMAGE TO GRAYSCALE FOR EASY PROCESSING
    gmi = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gmi = cv2.resize(gmi, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    gmi = cv2.medianBlur(gmi, 3)
    _, gmi = cv2.threshold(gmi, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # gmi = cv2.adaptiveThreshold(gmi, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY, 11, 2)
# Optionally: deskew, resize, sharpen
    kernel = np.array([[0, -1, 0],[-1, 5,-1], [0, -1, 0]])
    gmi = cv2.filter2D(gmi, -1, kernel)
    # kernel = np.ones((1, 1), np.uint8)
    # gmi = cv2.morphologyEx(gmi, cv2.MORPH_OPEN, kernel)
    # clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    # gmi = clahe.apply(gmi)

    return gmi



def extract_details(image_path):
    img = cv2.imread(image_path)

    if img is None:
        return {"error": "Error loading the image"}

    processed_img = preProcessor(img)
    result = reader.readtext(processed_img)

    details = {
        "Name": None,
        "DOB": None,
        "Gender": None,
        "Result": None,
    }

    for item in result:
        # Defensive check: skip invalid OCR results
        if isinstance(item, (list, tuple)) and len(item) == 3:
            try:
                _p, text, _t = item
                text_clean = str(text).strip()
            except Exception:
                continue # skip if unpacking fails

        text_clean = text.strip()
        details["Result"] = str(result)
        # Extract DOB
        if "DO" in text_clean.upper():
            details["DOB"] = text_clean.split(":")[-1].strip()

        # Extract Gender
        elif "MA" in text_clean.upper() or "FEMA" in text_clean.upper():
            details["Gender"] = text_clean

        # Extract Name (very naive logic)
        elif (
            any(c.isalpha() for c in text_clean) and
            " " in text_clean and
            not text_clean.upper().startswith("GOVERNMENT")
        ):
            if details["Name"] is None and text_clean.replace(" ", "").isalpha():
                details["Name"] = text_clean

    return details