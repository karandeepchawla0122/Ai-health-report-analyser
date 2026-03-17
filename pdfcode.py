import pdfplumber
import re


def extract_values_from_pdf(uploaded_file):

    text = ""

    try:
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception:
        return None

    if not text:
        return None

    data = {
        "hemoglobin": None,
        "total_cholesterol": None,
        "ldl": None,
        "hdl": None,
        "blood_sugar": None,
        "blood_pressure": None,
        "raw_text": text
    }

    # Hemoglobin
    match = re.search(r"hemoglobin.*?(\d+\.?\d*)", text, re.IGNORECASE)
    if match:
        data["hemoglobin"] = float(match.group(1))

    # Total Cholesterol
    match = re.search(r"total\s*cholesterol.*?(\d+\.?\d*)", text, re.IGNORECASE)
    if match:
        data["total_cholesterol"] = float(match.group(1))

    # LDL
    match = re.search(r"\bldl.*?(\d+\.?\d*)", text, re.IGNORECASE)
    if match:
        data["ldl"] = float(match.group(1))

    # HDL
    match = re.search(r"\bhdl.*?(\d+\.?\d*)", text, re.IGNORECASE)
    if match:
        data["hdl"] = float(match.group(1))

    # Blood Sugar / Glucose
    match = re.search(r"(glucose|blood sugar).*?(\d+\.?\d*)", text, re.IGNORECASE)
    if match:
        data["blood_sugar"] = float(match.group(2))

    # Blood Pressure
    bp_match = re.search(r"(\d{2,3})\s*/\s*(\d{2,3})", text)
    if bp_match:
        data["blood_pressure"] = float(bp_match.group(1))

    return data