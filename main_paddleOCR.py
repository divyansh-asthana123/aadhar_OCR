import cv2
import re
import numpy as np
from paddleocr import PaddleOCR


# Initialize PaddleOCR reader (supports English + Hindi if you want: ['en', 'hi'])
ocr = PaddleOCR(
    lang='en',
    text_detection_model_name="PP-OCRv5_mobile_det",
    text_recognition_model_name="PP-OCRv5_mobile_rec",
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,
) 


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

    # Run PaddleOCR
    result = ocr.predict(img)

    details = {
        "Name": None,
        "DOB": None,
        "Gender": None,
    }

    # PaddleOCR returns: [[ [box, (text, confidence)], ... ]]
    for line in result[0]:
        try:
            text = line[1][0]  # Extract recognized text
        except Exception:
            continue

        text_clean = text.strip()

        # Extract DOB
        if "DOB" in text_clean.upper():
            details["DOB"] = text_clean.split(":")[-1].strip()

        # Extract Gender
        elif "MALE" in text_clean.upper() or "FEMALE" in text_clean.upper():
            details["Gender"] = text_clean

        # Extract Name (naive logic)
        elif (
            any(c.isalpha() for c in text_clean) and
            " " in text_clean and
            not text_clean.upper().startswith("GOVERNMENT")
        ):
            if details["Name"] is None and text_clean.replace(" ", "").isalpha():
                details["Name"] = text_clean

    return details


if __name__ == "__main__":
    image_path = "aadhar_sample.jpg"
    extracted = extract_details(image_path)
    print(extracted)
