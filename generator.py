import ollama
from typing import List, Dict
import json

class TestCaseGenerator:
    def __init__(self, model_name: str = "llama3.2"):
        self.model_name = model_name

    def generate_test_cases(self, user_input: str) -> List[Dict]:
        """
        Generates test cases based on user input using the defined prompt template.
        """
        
        system_prompt = """
        You are an expert QA Automation Engineer.
        Your task is to generate strict, detailed test cases based on the user's feature description.
        
        Output Format: JSON Array of Objects.
        Each object must have:
        - id: string (unique identifier, e.g., TC-001)
        - title: string (concise title)
        - description: string (what is being tested)
        - preconditions: string (optional setup)
        - steps: list of strings (action steps)
        - expected_result: string (pass criteria)
        - priority: string (Low, Medium, High)

        Do not output anything else. Just the JSON array.
        """

        try:
            response = ollama.chat(model=self.model_name, messages=[
                {
                    'role': 'system',
                    'content': system_prompt,
                },
                {
                    'role': 'user',
                    'content': f"Feature Description: {user_input}",
                },
            ])
            
            content = response['message']['content']
            # Basic cleanup if the model adds markdown code blocks
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                content = content.split("```")[1].split("```")[0].strip()
                
            return json.loads(content)

        except Exception as e:
            return [{"error": str(e)}]

if __name__ == "__main__":
    # Test locally
    gen = TestCaseGenerator()
    print(gen.generate_test_cases("Login page with email and password"))
