import os
import zipfile

def unzip_folder(zip_path, extract_to):
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)

def zip_folder(folder_path):
    zip_path = folder_path.rstrip('/').rstrip('\\') + '.zip'
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, _, files in os.walk(folder_path):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, folder_path)
                zipf.write(file_path, arcname)
    return zip_path

def get_file_list(folder):
    file_list = []
    for root, _, files in os.walk(folder):
        for file in files:
            file_list.append(os.path.relpath(os.path.join(root, file), folder))
    return file_list

def get_file_content(file_path):
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        return f.read() 