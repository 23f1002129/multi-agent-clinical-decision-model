import fitz  # PyMuPDF
import re
import json

def extract_text_from_pdf(pdf_path):
    """Extracts raw text from all pages of the PDF."""
    doc = fitz.open(pdf_path)
    all_text = ""
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        all_text += page.get_text("text") + "\n"
    return all_text

def parse_patient_data(raw_text):
    """Extracts structured patient data from raw PDF text."""
    data = {}

    # Extract Name, Age, Gender using regex
    name_match = re.search(r"Name[:\-]?\s*([A-Za-z\s]+)", raw_text, re.IGNORECASE)
    age_match = re.search(r"Age[:\-]?\s*(\d+)", raw_text, re.IGNORECASE)
    gender_match = re.search(r"(Male|Female|Other)", raw_text, re.IGNORECASE)

    if name_match:
        data["name"] = name_match.group(1).strip()
    if age_match:
        data["age"] = int(age_match.group(1))
    if gender_match:
        data["gender"] = gender_match.group(1).capitalize()

    # Extract symptoms (comma-separated list)
    symptoms_match = re.search(r"Symptoms[:\-]?\s*([A-Za-z,\s]+)", raw_text, re.IGNORECASE)
    if symptoms_match:
        symptoms = [s.strip().lower() for s in symptoms_match.group(1).split(",")]
        data["symptoms"] = symptoms

    # Extract simple lab values (example: WBC and CRP)
    labs = {}
    wbc_match = re.search(r"WBC[:\-]?\s*(\d+)", raw_text, re.IGNORECASE)
    crp_match = re.search(r"CRP[:\-]?\s*(\d+)", raw_text, re.IGNORECASE)

    if wbc_match:
        labs["WBC"] = int(wbc_match.group(1))
    if crp_match:
        labs["CRP"] = int(crp_match.group(1))

    if labs:
        data["labs"] = labs

    return data
