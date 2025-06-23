from flask import Flask, render_template, request, send_file, jsonify
from converter import convert_code
from language_detector import detect_language_from_extension, get_target_extension, is_convertible_file, is_non_convertible_file
import os
import tempfile
import zipfile
import io

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/convert", methods=["POST"])
def convert():
    files = request.files.getlist("file")
    target_language = request.form["target_language"]
    optimization = request.form.get("optimization", "standard")
    include_comments = request.form.get("include_comments", "false").lower() == "true"
    
    results = []
    
    # Index files (0, 1, 2, 3... 9)
    for index, uploaded_file in enumerate(files):
        # Read file content once and store it
        try:
            file_content = uploaded_file.read()
            code = file_content.decode("utf-8", errors='replace')
        except Exception as e:
            print(f"Error reading file {uploaded_file.filename}: {e}")
            code = ""
        
        print(f"Processing file {index}: {uploaded_file.filename}")
        print(f"File content length: {len(code)} characters")
        print(f"Received code from {uploaded_file.filename}:\n", code)
        print(f"Optimization: {optimization}, Include Comments: {include_comments}")
        
        # Check if file is non-convertible
        if is_non_convertible_file(uploaded_file.filename):
            print(f"File {uploaded_file.filename} is non-convertible, copying as-is")
            print(f"Non-convertible file content: {repr(code)}")
            results.append({
                "index": index,
                "filename": uploaded_file.filename,
                "source_language": "Non-convertible",
                "target_language": "Non-convertible",
                "target_extension": uploaded_file.filename.split('.')[-1],
                "optimization": "none",
                "converted_code": code,  # Use original content exactly
                "is_non_convertible": True
            })
            continue
        
        # Check if file is convertible
        if not is_convertible_file(uploaded_file.filename):
            results.append({
                "index": index,
                "filename": uploaded_file.filename,
                "error": "Unsupported file type"
            })
            continue
        
        source_language = detect_language_from_extension(uploaded_file.filename)
        if source_language == "Unknown":
            results.append({
                "index": index,
                "filename": uploaded_file.filename,
                "error": "Unsupported file type"
            })
            continue
            
        converted_code = convert_code(code, source_language, target_language, optimization, include_comments)
        target_extension = get_target_extension(target_language)
        
        # Check if conversion was successful
        if converted_code.startswith("Error calling Code Llama"):
            results.append({
                "index": index,
                "filename": uploaded_file.filename,
                "error": f"Conversion failed: {converted_code}"
            })
            continue
        
        results.append({
            "index": index,
            "filename": uploaded_file.filename,
            "source_language": source_language,
            "target_language": target_language,
            "target_extension": target_extension,
            "optimization": optimization,
            "converted_code": converted_code,
            "is_non_convertible": False
        })
    
    return {"results": results}

@app.route("/download/<int:file_index>", methods=["POST"])
def download_file(file_index):
    data = request.get_json()
    filename = data.get("filename")
    converted_code = data.get("converted_code")
    target_extension = data.get("target_extension")
    is_non_convertible = data.get("is_non_convertible", False)
    
    # For non-convertible files, keep original extension
    if is_non_convertible:
        new_filename = filename  # Keep original filename
        # Use binary mode for non-convertible files to preserve content exactly
        with tempfile.NamedTemporaryFile(mode='wb', delete=False) as temp_file:
            temp_file.write(converted_code.encode('utf-8', errors='replace'))
            temp_file_path = temp_file.name
    else:
        # Strip original extension and add target extension
        base_name = os.path.splitext(filename)[0]
        new_filename = f"{base_name}.{target_extension}"
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix=f'.{target_extension}', delete=False) as temp_file:
            temp_file.write(converted_code)
            temp_file_path = temp_file.name
    
    return send_file(
        temp_file_path,
        as_attachment=True,
        download_name=new_filename,
        mimetype='text/plain'
    )

@app.route("/download-all", methods=["POST"])
def download_all_files():
    data = request.get_json()
    results = data.get("results", [])
    
    # Create a zip file in memory
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
        for result in results:
            if not result.get("error"):
                filename = result.get("filename")
                converted_code = result.get("converted_code")
                target_extension = result.get("target_extension")
                is_non_convertible = result.get("is_non_convertible", False)
                
                # For non-convertible files, keep original filename
                if is_non_convertible:
                    new_filename = filename  # Keep original filename
                    # Add file to zip with original content
                    zip_file.writestr(new_filename, converted_code.encode('utf-8', errors='replace'))
                else:
                    # Strip original extension and add target extension
                    base_name = os.path.splitext(filename)[0]
                    new_filename = f"{base_name}.{target_extension}"
                    # Add file to zip
                    zip_file.writestr(new_filename, converted_code)
    
    zip_buffer.seek(0)
    
    return send_file(
        zip_buffer,
        as_attachment=True,
        download_name="converted_files.zip",
        mimetype='application/zip'
    )

if __name__ == "__main__":
    app.run(debug=True)