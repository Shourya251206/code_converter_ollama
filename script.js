const uploadForm = document.getElementById('uploadForm');
const folderInput = document.getElementById('folderInput');
const languageSelect = document.getElementById('languageSelect');
const progress = document.getElementById('progress');
const fileList = document.getElementById('fileList');
const filesUl = document.getElementById('files');
const downloadBtn = document.getElementById('downloadBtn');
const modal = document.getElementById('modal');
const filePreview = document.getElementById('filePreview');
const closeModal = document.querySelector('.close');

let uploadedFolder = '';
let zipPath = '';
let convertedFiles = [];

uploadForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const file = folderInput.files[0];
  const targetLang = languageSelect.value;
  if (!file || !targetLang) return;

  progress.classList.remove('hidden');
  progress.textContent = 'Uploading...';

  // Upload zip
  const formData = new FormData();
  formData.append('file', file);
  const uploadRes = await fetch('http://localhost:5000/upload', {
    method: 'POST',
    body: formData
  });
  const uploadData = await uploadRes.json();
  if (!uploadRes.ok) {
    progress.textContent = uploadData.error || 'Upload failed.';
    return;
  }
  uploadedFolder = uploadData.folder;
  progress.textContent = 'Converting...';

  // Convert
  const convertRes = await fetch('http://localhost:5000/convert', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ folder: uploadedFolder.replace('.zip', ''), target_lang: targetLang })
  });
  const convertData = await convertRes.json();
  if (!convertRes.ok) {
    progress.textContent = convertData.error || 'Conversion failed.';
    return;
  }
  zipPath = convertData.zip_path;
  progress.textContent = 'Fetching file list...';

  // List files
  const listRes = await fetch('http://localhost:5000/list');
  const listData = await listRes.json();
  convertedFiles = listData.files;
  renderFileList();
  progress.classList.add('hidden');
  fileList.classList.remove('hidden');
});

downloadBtn.addEventListener('click', () => {
  if (!zipPath) return;
  window.open(`http://localhost:5000/download?zip_path=${encodeURIComponent(zipPath)}`);
});

function renderFileList() {
  filesUl.innerHTML = '';
  convertedFiles.forEach(file => {
    const li = document.createElement('li');
    li.textContent = file;
    const btn = document.createElement('button');
    btn.textContent = 'Preview';
    btn.onclick = () => previewFile(file);
    li.appendChild(btn);
    filesUl.appendChild(li);
  });
}

async function previewFile(file) {
  const res = await fetch(`http://localhost:5000/preview?file_path=${encodeURIComponent('converted_files/' + file)}`);
  const data = await res.json();
  filePreview.textContent = data.content;
  modal.classList.remove('hidden');
}

closeModal.onclick = () => {
  modal.classList.add('hidden');
};

window.onclick = (event) => {
  if (event.target === modal) {
    modal.classList.add('hidden');
  }
}; 