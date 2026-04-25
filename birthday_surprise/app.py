from flask import Flask, request, render_template, redirect, url_for, jsonify, send_from_directory
import os, uuid, json
from werkzeug.utils import secure_filename

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED

@app.route('/')
def index():
    return redirect(url_for('create'))

@app.route('/create')
def create():
    return render_template('create.html')

@app.route('/upload', methods=['POST'])
def upload():
    files = request.files.getlist('photos')
    captions = request.form.getlist('captions')
    recipient_name = request.form.get('recipient_name', 'Mom')
    sender_name = request.form.get('sender_name', '')
    message = request.form.get('message', '')

    if not files or all(f.filename == '' for f in files):
        return jsonify({'error': 'No files uploaded'}), 400

    unique_id = str(uuid.uuid4())
    folder = os.path.join(UPLOAD_FOLDER, unique_id)
    os.makedirs(folder, exist_ok=True)

    saved = []
    for i, file in enumerate(files):
        if file and file.filename and allowed(file.filename):
            ext = file.filename.rsplit('.', 1)[1].lower()
            fname = f"photo_{i}.{ext}"
            file.save(os.path.join(folder, fname))
            saved.append({
                'filename': fname,
                'caption': captions[i] if i < len(captions) else ''
            })

    if not saved:
        return jsonify({'error': 'No valid image files'}), 400

    meta = {
        'recipient_name': recipient_name,
        'sender_name': sender_name,
        'message': message,
        'photos': saved
    }
    with open(os.path.join(folder, 'meta.json'), 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False)

    scheme = request.headers.get('X-Forwarded-Proto', request.scheme)
    host = request.headers.get('X-Forwarded-Host', request.host)
    link = f"{scheme}://{host}{url_for('surprise', uid=unique_id)}"
    return jsonify({'link': link, 'id': unique_id})

@app.route('/surprise/<uid>')
def surprise(uid):
    uid = uid.replace('/', '').replace('..', '')
    folder = os.path.join(UPLOAD_FOLDER, uid)
    meta_path = os.path.join(folder, 'meta.json')
    if not os.path.exists(meta_path):
        return render_template('404.html'), 404
    with open(meta_path, encoding='utf-8') as f:
        meta = json.load(f)
    return render_template('surprise.html', uid=uid, meta=meta)

@app.route('/photo/<uid>/<filename>')
def photo(uid, filename):
    uid = uid.replace('/', '').replace('..', '')
    filename = filename.replace('/', '').replace('..', '')
    folder = os.path.join(UPLOAD_FOLDER, uid)
    return send_from_directory(folder, filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)