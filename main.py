import cv2
import re
import numpy as np
from paddleocr import PaddleOCR
from detailsParser import parse_details_from_Aadhar
from extractRecTexts import extract_rec_texts
from preprocessor import preProcessor


# Initialize PaddleOCR reader (supports English + Hindi if you want: ['en', 'hi'])
ocr = PaddleOCR(
    lang='en',
    text_detection_model_name="PP-OCRv5_mobile_det",
    text_recognition_model_name="PP-OCRv5_mobile_rec",
    use_doc_orientation_classify=False,
    use_doc_unwarping=False,
    use_textline_orientation=False,
) 

import re


def extract_details(image_path):
    img = cv2.imread(image_path)
    if img is None:
        return {"error": "Error loading the image"}

    # processed_img = preProcessor(img)

    # Run PaddleOCR
    result = ocr.predict(img)

    details = {
        "Name": None,
        "DOB": None,
        "Gender": None,
        "Aadhar No.": None,
        "Result": None,
    }

    # # PaddleOCR returns: [[ [box, (text, confidence)], ... ]]
    # for line in result[0]:
    #     try:
    #         text = line[1][0]  # Extract recognized text
    #     except Exception:
    #         continue
    """Extract recognized texts from PaddleOCR output."""
    
    # print(type(result))
    # ocr_output = str(result)

    rec_texts = extract_rec_texts(result)
    print((rec_texts))

    details = parse_details_from_Aadhar(rec_texts)
    return details


if __name__ == "__main__":
    image_path = "aadhar_sample.jpg"
    extracted = extract_details(image_path)
    print(extracted)
