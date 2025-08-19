import re

def parse_details_from_Aadhar(ocr_texts):
    """
    ocr_texts: list of lists of strings (e.g.
      [['R','GOVERNMENTOF INDIA','T9T','Prakash Ranjan','FAF/DOB:05/07/1994','9q/MALE','91830074 6619',...]]
    )
    Returns dict with Name, DOB, Gender, Aadhar No.
    """

    # Flatten
    flat = [t.strip() for sub in ocr_texts for t in sub if isinstance(t, str)]

    details = {"Name": None, "DOB": None, "Gender": None, "Aadhar No.": None}

    # ---------- helpers ----------
    def norm_letters(s: str) -> str:
        # Uppercase + letters-only (remove spaces/punct) for tolerant matching
        return re.sub(r'[^A-Z]', '', s.upper())

    def format_aadhaar(num: str) -> str:
        num = re.sub(r'\D', '', num)  # keep digits only
        if len(num) == 12:
            return f"{num[0:4]} {num[4:8]} {num[8:12]}"
        return None

    # ---------- Name (your rule) ----------
    # Find index of the "GOVERNMENT OF INDIA" line (tolerant to spacing/OCR glitches)
    pivot_idx = None
    for i, txt in enumerate(flat):
        n = norm_letters(txt)
        if "GOVERNMENTOFINDIA" in n:
            pivot_idx = i
            break

    if pivot_idx is not None:
        for j in range(pivot_idx + 1, len(flat)):
            cand = flat[j]
            # first string after pivot with NO digits
            if not re.search(r'\d', cand):
                # ignore common non-name noise
                up = cand.upper()
                if not any(k in up for k in ["GOVERNMENT", "INDIA", "DOB", "AADHAAR", "SCANNED", "CAMSCANNER"]):
                    details["Name"] = cand
                    break

    # Fallback (if pivot not found): first alpha-only line that isn’t a header/field
    if details["Name"] is None:
        for cand in flat:
            if not re.search(r'\d', cand):
                up = cand.upper()
                if not any(k in up for k in ["GOVERNMENT", "INDIA", "DOB", "AADHAAR", "SCANNED", "CAMSCANNER"]):
                    details["Name"] = cand
                    break

    # ---------- DOB ----------
    for txt in flat:
        m = re.search(r'(\d{2}[/-]\d{2}[/-]\d{4})', txt)
        if m:
            details["DOB"] = m.group(1)
            break

    # ---------- Gender ----------
    for txt in flat:
        up = txt.upper()
        if "FEMALE" in up:
            details["Gender"] = "Female"
            break
        if "MALE" in up:
            details["Gender"] = "Male"
            break

    # ---------- Aadhaar ----------
    for txt in flat:
        formatted = format_aadhaar(txt)
        if formatted:
            details["Aadhar No."] = formatted
            break

    return details
