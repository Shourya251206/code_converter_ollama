# Code Converter Web App

## Features
- Upload a folder of code files
- Convert code to another language using CodeLlama via Ollama
- Download converted files as a zip
- Preview converted files in browser

## Setup
1. Install Python 3.8+
2. Install Ollama and pull the CodeLlama model:
   ```
   ollama pull codellama
   ollama serve
   ```
3. Install backend dependencies:
   ```
   cd backend
   pip install -r requirements.txt
   ```
4. Run the Flask server:
   ```
   python app.py
   ```
5. Open `frontend/index.html` in your browser.

## Notes
- Ollama must be running locally on port 11434.
- Supported file types: .py, .js, .ts, .java, .cpp, .c, .cs, .rb, .go, .php 