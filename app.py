
from flask import Flask, request, jsonify, send_from_directory, send_file
from werkzeug.utils import secure_filename
import os, sqlite3, datetime, csv
from PIL import Image
import numpy as np

try:
    import tensorflow as tf
    TF_AVAILABLE = True
except Exception:
    TF_AVAILABLE = False

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__, static_folder='static', template_folder='.')
conn = sqlite3.connect('site_logs.db', check_same_thread=False)
c = conn.cursor()
c.execute('CREATE TABLE IF NOT EXISTS logs (id INTEGER PRIMARY KEY, type TEXT, content TEXT, result TEXT, ts TEXT)')
conn.commit()

MODEL_PATH = os.path.join('model','breast_cancer_model.h5')
model = None
if TF_AVAILABLE and os.path.exists(MODEL_PATH):
    try:
        model = tf.keras.models.load_model(MODEL_PATH, compile=False)
        print('Model loaded.')
    except Exception as e:
        print('Model load failed:', e)

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/analyze.html')
def analyze_page():
    return send_from_directory('.', 'analyze.html')

@app.route('/chat.html')
def chat_page():
    return send_from_directory('.', 'chat.html')

@app.route('/dashboard.html')
def dashboard_page():
    return send_from_directory('.', 'dashboard.html')

@app.route('/download_logs')
def download_logs():
    cur = conn.cursor()
    cur.execute('SELECT * FROM logs')
    rows = cur.fetchall()
    path = 'logs_export.csv'
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['id','type','content','result','ts'])
        writer.writerows(rows)
    return send_file(path, as_attachment=True)

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'image' not in request.files:
        return jsonify({'error':'No image'}), 400
    f = request.files['image']
    filename = secure_filename(f.filename)
    savepath = os.path.join(UPLOAD_FOLDER, filename)
    f.save(savepath)
    img = Image.open(savepath).convert('RGB')
    arr = np.array(img.resize((64,64))).mean()/255.0
    prediction = None
    confidence = None
    if model is not None:
        try:
            img_arr = np.array(img.resize((224,224))).astype('float32')/255.0
            img_arr = np.expand_dims(img_arr, axis=0)
            score = float(model.predict(img_arr)[0][0])
            prediction = 'Malignant' if score>0.5 else 'Benign'
            confidence = max(score, 1-score)
        except Exception as e:
            prediction = None
    if prediction is None:
        if arr < 0.45:
            prediction = 'Malignant-like (demo heuristic)'
            confidence = 0.62
        else:
            prediction = 'Benign-like (demo heuristic)'
            confidence = 0.88
    cur = conn.cursor()
    cur.execute('INSERT INTO logs (type, content, result, ts) VALUES (?,?,?,?)',
                ('upload', filename, f'{prediction} ({confidence:.2f})', datetime.datetime.now().isoformat()))
    conn.commit()
    return jsonify({'prediction':prediction, 'confidence':confidence})

from chatbot_logic import get_chatbot_reply
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    msg = data.get('message','')
    reply = get_chatbot_reply(msg)
    cur = conn.cursor()
    cur.execute('INSERT INTO logs (type, content, result, ts) VALUES (?,?,?,?)',
                ('chat', msg, reply, datetime.datetime.now().isoformat()))
    conn.commit()
    return jsonify({'reply': reply})

@app.route('/<path:path>')
def static_proxy(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
