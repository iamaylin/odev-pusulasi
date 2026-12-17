import requests

MODEL = "qwen2.5:7b"
OLLAMA_URL = "http://localhost:11434/api/chat"


def generate_response(messages, response_format=None):

    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.2,
            "seed": 42
        }
    }

    if response_format is not None:
        payload["format"] = response_format

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    return response.json()["message"]["content"]