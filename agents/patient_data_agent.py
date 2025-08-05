from huggingface_hub import InferenceClient
import os
class PatientDataAgent:
    def __init__(self, hf_token: str):
        self.client = InferenceClient(api_key=hf_token)
        self.model_name = "mistralai/Mistral-7B-Instruct-v0.2"  # Chat model

    def extract_patient_data(self, raw_text: str) -> str:
        """Send raw PDF text to LLM and get structured patient JSON."""
        prompt = f"""
        You are a medical assistant AI.
        Extract the following fields from the report:

        - Patient Name
        - Age
        - Gender
        - Symptoms (as a list)
        - Diagnosis
        - Lab Results (as key-value pairs)
        - Past Medical History

        Return valid JSON only. No extra text.

        Medical Report:
        {raw_text[:2500]}
        """

        # Use conversational mode for chat model
        response = self.client.chat_completion(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500
        )

        return response.choices[0].message["content"]


if __name__ == "__main__":

    HF_TOKEN = os.getenv("HF_TOKEN")  # Use environment variable
  # Put your Hugging Face token
    from pdf_utils import extract_text_from_pdf

    pdf_path = "Sample-filled-in-MR.pdf"
    raw_text = extract_text_from_pdf(pdf_path)

    agent = PatientDataAgent(HF_TOKEN)
    result = agent.extract_patient_data(raw_text)

    print("=== LLM Extracted Patient Data JSON ===")
    print(result)
