from flask import Flask, render_template, request
import sqlite3
import os

app = Flask(__name__)

# ================= FOLDERS =================

UPLOAD_FOLDER = 'static/videos'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

video_name = ""

# ================= HOME PAGE =================

@app.route('/')
def home():

    global video_name

    return render_template(
        'index.html',
        video_name=video_name
    )

# ================= LOGIN PAGE =================

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        conn = sqlite3.connect('studytube.db')

        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )

        conn.commit()
        conn.close()

        return "✅ User Saved Successfully"

    return render_template('login.html')

# ================= VIDEO UPLOAD =================

@app.route('/upload', methods=['GET', 'POST'])
def upload():

    global video_name

    if request.method == 'POST':

        video = request.files['video']

        if video:

            video_name = video.filename

            video.save(
                os.path.join(
                    app.config['UPLOAD_FOLDER'],
                    video.filename
                )
            )

            return "🎥 Video Uploaded Successfully"

    return render_template('upload.html')

# ================= AI PAGE =================

@app.route('/ai', methods=['GET', 'POST'])
def ai():

    answer = ""

    if request.method == 'POST':

        question = request.form['question']

        answer = "AI Answer: " + question

    return render_template(
        'ai.html',
        answer=answer
    )

# ================= NOTES PAGE =================

@app.route('/notes', methods=['GET', 'POST'])
def notes():

    if request.method == 'POST':

        pdf = request.files['pdf']

        if pdf:

            pdf.save(
                os.path.join(
                    'static/notes',
                    pdf.filename
                )
            )

            return "📂 Notes Uploaded Successfully"

    return render_template('notes.html')

# ================= DASHBOARD PAGE =================

@app.route('/dashboard')
def dashboard():

    return render_template('dashboard.html')

# ================= RUN APP =================

if __name__ == '__main__':
    app.run(debug=True)