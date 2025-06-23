import subprocess
import sys

def ask_codellama(prompt: str, model="codellama"):
    try:
        result = subprocess.run(
            ["ollama", "run", model],
            input=prompt,
            text=True,
            encoding='utf-8',
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            errors='replace'  # Replace problematic characters instead of failing
        )
        return result.stdout
    except Exception as e:
        return f"Error calling Code Llama: {e}"