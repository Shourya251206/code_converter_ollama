from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import zipfile
from code_converter import convert_folder
from utils import unzip_folder, zip_folder, get_file_list, get_file_content

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'uploads'
CONVERTED_FOLDER = 'converted_files'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CONVERTED_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload_zip():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    zip_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(zip_path)
    unzip_folder(zip_path, UPLOAD_FOLDER)
    return jsonify({'message': 'Upload successful', 'folder': file.filename}), 200

@app.route('/convert', methods=['POST'])
def convert():
    data = request.json
    src_folder = os.path.join(UPLOAD_FOLDER, data['folder'])
    target_lang = data['target_lang']
    convert_folder(src_folder, CONVERTED_FOLDER, target_lang)
    zip_path = zip_folder(CONVERTED_FOLDER)
    return jsonify({'message': 'Conversion successful', 'zip_path': zip_path}), 200

@app.route('/download', methods=['GET'])
def download_zip():
    zip_path = request.args.get('zip_path')
    return send_file(zip_path, as_attachment=True)

@app.route('/preview', methods=['GET'])
def preview_file():
    file_path = request.args.get('file_path')
    content = get_file_content(file_path)
    return jsonify({'content': content})

@app.route('/list', methods=['GET'])
def list_files():
    files = get_file_list(CONVERTED_FOLDER)
    return jsonify({'files': files})

if __name__ == '__main__':
    app.run(debug=True, port=5000) 