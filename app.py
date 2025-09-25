import os
from flask import Flask, request, render_template, send_from_directory, flash, redirect, url_for
from werkzeug.utils import secure_filename
from stegano import lsb

# --- Configuration ---
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'bmp', 'jpg', 'jpeg'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['SECRET_KEY'] = 'a_secret_key_for_flash_messages'  # change for security

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# --- Helper ---
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# --- Routes ---
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'image' not in request.files:
            flash('No file part in request.')
            return redirect(request.url)

        file = request.files['image']
        if file.filename == '':
            flash('No file selected.')
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            # --- Encode ---
            if 'encode' in request.form:
                secret_message = request.form.get('secret', '').strip()
                if not secret_message:
                    flash('Secret message cannot be empty.')
                    return redirect(request.url)

                try:
                    encoded_image = lsb.hide(filepath, secret_message)
                    encoded_filename = 'encoded_' + filename
                    encoded_filepath = os.path.join(app.config['UPLOAD_FOLDER'], encoded_filename)
                    encoded_image.save(encoded_filepath)

                    return render_template('result.html', encoded=True, image_name=encoded_filename)
                except Exception as e:
                    flash(f'Encoding failed: {str(e)}')
                    return redirect(request.url)

            # --- Decode ---
            elif 'decode' in request.form:
                try:
                    secret_message = lsb.reveal(filepath)
                    if not secret_message:
                        secret_message = "No hidden message found in this image."
                except Exception:
                    secret_message = "Error decoding image. Ensure it has a hidden message."

                return render_template('result.html', decoded=True, message=secret_message)

        else:
            flash('Invalid file type. Allowed: PNG, JPG, JPEG, BMP')
            return redirect(request.url)

    return render_template('index.html')


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
