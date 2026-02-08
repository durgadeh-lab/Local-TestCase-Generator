import ollama
import sys
import json

def generate_response(model, system_prompt, user_message):
    """
    Deterministic tool to call Ollama.
    """
    try:
        response = ollama.chat(model=model, messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_message},
        ])
        return response['message']['content']
    except Exception as e:
        return json.dumps({"error": str(e)})

if __name__ == "__main__":
    # CLI Interface for the tool
    if len(sys.argv) < 4:
        print("Usage: python generate_llm_response.py <model> <system_prompt_file> <user_message>")
        sys.exit(1)
    
    model = sys.argv[1]
    sys_prompt_path = sys.argv[2]
    user_msg = sys.argv[3]

    with open(sys_prompt_path, 'r') as f:
        sys_prompt = f.read()

    print(generate_response(model, sys_prompt, user_msg))
