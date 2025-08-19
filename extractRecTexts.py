def extract_rec_texts(ocr_output):
    """Extract all rec_texts values from a list of OCR results."""
    rec_texts = []
    for item in ocr_output:
        if isinstance(item, dict) and "rec_texts" in item:
            rec_texts.append(item["rec_texts"])
    return rec_texts