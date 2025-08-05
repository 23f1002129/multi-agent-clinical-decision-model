from pdf_utils import extract_text_from_pdf
from patient_data_agent import PatientDataAgent
from disease_knowledge_agent import DiseaseKnowledgeAgent

import os

HF_TOKEN = os.getenv("HF_TOKEN")  # Use environment variable

# Step 1: Extract patient JSON
pdf_path = "Sample-filled-in-MR.pdf"
raw_text = extract_text_from_pdf(pdf_path)

patient_agent = PatientDataAgent(HF_TOKEN)
patient_json = patient_agent.extract_patient_data(raw_text)

print("\n=== PATIENT DATA JSON ===")
print(patient_json)

# Step 2: Disease Knowledge Agent
disease_agent = DiseaseKnowledgeAgent(HF_TOKEN)
disease_suggestions = disease_agent.suggest_diseases(patient_json)

print("\n=== PROBABLE DISEASES JSON ===")
print(disease_suggestions)



