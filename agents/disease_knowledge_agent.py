from huggingface_hub import InferenceClient
import json
import re

class DiseaseKnowledgeAgent:
    def __init__(self, hf_token: str):
        self.client = InferenceClient(api_key=hf_token)
        self.model_name = "mistralai/Mistral-7B-Instruct-v0.2"  # chat model

    def suggest_diseases(self, patient_json: dict) -> dict:
        patient_summary = json.dumps(patient_json, indent=2)

        prompt = f"""
        You are a clinical reasoning AI.
        Given the patient data below, list the top 3 probable diseases or conditions.
        
        STRICT RULES:
        1. Output valid JSON only.
        2. Use this JSON schema:
        {{
            "probable_diseases": [
                {{"name": "Disease1", "reason": "Short reason"}},
                {{"name": "Disease2", "reason": "Short reason"}},
                {{"name": "Disease3", "reason": "Short reason"}}
            ]
        }}

        Patient Data:
        {patient_summary}

        Respond with JSON only. No extra text.
        """

        # ✅ Use chat_completion instead of text_generation
        response = self.client.chat_completion(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=400,
            temperature=0
        )

        output_text = response.choices[0].message["content"].strip()

        # Extract JSON block and fix quotes if needed
        if "{" in output_text and "}" in output_text:
            output_text = output_text[output_text.find("{"):output_text.rfind("}")+1]
        output_text = re.sub(r"'", '"', output_text)

        try:
            return json.loads(output_text)
        except:
            return {"raw_output": output_text}
