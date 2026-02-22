import requests

def ask_ollama(prompt):
    try:
        response = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        response.raise_for_status()
        data = response.json()
        return data.get("response", "No response returned.")

    except requests.exceptions.RequestException as e:
        return f"⚠️ Bot exception: {e}"