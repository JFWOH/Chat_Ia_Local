import requests
import json

def check_ollama_models():
    """Check available models in Ollama"""
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code == 200:
            models = response.json()
            print("Available models in Ollama:")
            for model in models.get("models", []):
                print(f"  - {model['name']}")
            return [model['name'] for model in models.get("models", [])]
        else:
            print(f"Error: {response.status_code}")
            return []
    except Exception as e:
        print(f"Error connecting to Ollama: {e}")
        print("Make sure Ollama is running: ollama serve")
        return []

def check_model_status(model_name):
    """Check if a specific model is available"""
    try:
        response = requests.post("http://localhost:11434/api/show", 
                               json={"name": model_name})
        if response.status_code == 200:
            model_info = response.json()
            print(f"\nModel: {model_name}")
            print(f"  Size: {model_info.get('size', 'Unknown')}")
            print(f"  Modified: {model_info.get('modified_at', 'Unknown')}")
            return True
        else:
            print(f"Model {model_name} not found")
            return False
    except Exception as e:
        print(f"Error checking model {model_name}: {e}")
        return False

if __name__ == "__main__":
    print("Checking Ollama models...")
    available_models = check_ollama_models()
    
    # Check specific models
    target_models = [
        "phi3-mini:latest",
        "phi3:latest",
        "deepseek-coder:6.7b-instruct-q4_K_M",
        "qwen2.5:7b"
    ]
    
    print("\nChecking target models:")
    for model in target_models:
        check_model_status(model)
