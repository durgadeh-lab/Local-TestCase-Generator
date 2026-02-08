import requests
import json
import sys

def verify_ollama_connection(model_name="llama3.2"):
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model_name,
        "prompt": "Hello, are you ready for testing?",
        "stream": False
    }
    
    print(f"Checking connection to Ollama ({model_name})...")
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        print("Success! Response from Ollama:")
        print(data.get("response", "No response text found"))
        return True
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to Ollama. Is it running on http://localhost:11434?")
        return False
    except requests.exceptions.HTTPError as e:
        print(f"Error: HTTP error occurred: {e}")
        if response.status_code == 404:
             print(f"Model '{model_name}' might not be pulled. Run 'ollama pull {model_name}'")
        return False
    except Exception as e:
        print(f"Error: An unexpected error occurred: {e}")
        return False

if __name__ == "__main__":
    if verify_ollama_connection():
        sys.exit(0)
    else:
        sys.exit(1)
