from flask import Flask, request, send_from_directory, render_template, send_file
import os
import qrcode
from io import BytesIO

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# Home Page
@app.route('/')
def index():
    files = os.listdir(UPLOAD_FOLDER)
    return render_template('index.html', files=files)


# Upload File
@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']

    if file:
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], file.filename))
        return render_template('success.html', filename=file.filename)

    return "Upload failed"


# Download File
@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


# Generate QR dynamically
@app.route('/qr/<filename>')
def generate_qr(filename):
    file_url = request.host_url + 'download/' + filename

    img = qrcode.make(file_url)

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    return send_file(buffer, mimetype='image/png')


if __name__ == '__main__':
    app.run(debug=True)