import os
import requests

SUPPORTED_EXTENSIONS = ['.py', '.js', '.ts', '.java', '.cpp', '.c', '.cs', '.rb', '.go', '.php']
OLLAMA_URL = 'http://localhost:11434/api/generate'
MODEL = 'codellama'

def convert_code(content, target_lang):
    prompt = f"Convert the following code to {target_lang}:\n\n{content}"
    response = requests.post(OLLAMA_URL, json={
        'model': MODEL,
        'prompt': prompt,
        'stream': False
    })
    if response.status_code == 200:
        return response.json().get('response', '')
    return ''

def convert_folder(src_folder, out_folder, target_lang):
    os.makedirs(out_folder, exist_ok=True)
    for root, _, files in os.walk(src_folder):
        for file in files:
            ext = os.path.splitext(file)[1]
            if ext in SUPPORTED_EXTENSIONS:
                src_path = os.path.join(root, file)
                with open(src_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                converted = convert_code(content, target_lang)
                rel_path = os.path.relpath(src_path, src_folder)
                out_path = os.path.join(out_folder, rel_path)
                os.makedirs(os.path.dirname(out_path), exist_ok=True)
                with open(out_path, 'w', encoding='utf-8') as f:
                    f.write(converted) 