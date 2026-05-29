from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import os

# =========================
# FLASK APP
# =========================

app = Flask(__name__)

# =========================
# DATABASE
# =========================

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///studytube.db'
app.config['UPLOAD_FOLDER'] = 'static/uploads'

db = SQLAlchemy(app)

# =========================
# VIDEO MODEL
# =========================

class Video(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200)
    )

    filename = db.Column(
        db.String(200)
    )

# =========================
# HOME PAGE
# =========================

@app.route('/')
def home():

    videos = Video.query.all()

    return render_template(
        'index.html',
        videos=videos
    )

# =========================
# UPLOAD PAGE
# =========================

@app.route('/upload', methods=['GET', 'POST'])
def upload():

    error = ""

    if request.method == 'POST':

        title = request.form['title'].lower()

        file = request.files['video']

        # =========================
        # STUDY KEYWORDS
        # =========================

        study_keywords = [

            # SCHOOL

            "nursery",
            "kg",
            "lkg",
            "ukg",

            "class 1",
            "class 2",
            "class 3",
            "class 4",
            "class 5",
            "class 6",
            "class 7",
            "class 8",
            "class 9",
            "class 10",
            "class 11",
            "class 12",

            "cbse",
            "icse",
            "ncert",

            # SUBJECTS

            "math",
            "maths",
            "science",
            "physics",
            "chemistry",
            "biology",
            "english",
            "hindi",
            "history",
            "geography",
            "sst",
            "computer",
            "coding",
            "python",
            "java",
            "ai",
            "education",
            "lecture",
            "study",

            # COMPETITIVE EXAMS

            "jee",
            "neet",
            "upsc",
            "bpsc",
            "ssc",
            "bank",
            "railway",
            "nda",
            "cds",
            "cat",
            "gate",
            "clat",
            "cuet",
            "iit",

            # COMMERCE

            "ca",
            "cs",
            "cma",
            "accountancy",
            "economics",
            "business studies",

            # GOVT EXAMS

            "up police",
            "ssc cgl",
            "ssc gd",
            "airforce",
            "navy",
            "army",

            # EXTRA

            "competitive",
            "exam",
            "preparation",
            "tutorial",
            "course",
            "training"

        ]

        # =========================
        # CHECK STUDY VIDEO
        # =========================

        allowed = False

        for word in study_keywords:

            if word in title:
                allowed = True

        # =========================
        # BLOCK NON STUDY VIDEOS
        # =========================

        if not allowed:

            error = "❌ Only Study Videos Allowed"

            return render_template(
                'upload.html',
                error=error
            )

        # =========================
        # SAVE VIDEO
        # =========================

        if file:

            filename = file.filename

            filepath = os.path.join(
                app.config['UPLOAD_FOLDER'],
                filename
            )

            file.save(filepath)

            new_video = Video(
                title=title,
                filename=filename
            )

            db.session.add(new_video)

            db.session.commit()

            return redirect('/')

    return render_template(
        'upload.html',
        error=error
    )

# =========================
# AI PAGE
# =========================

@app.route('/ai', methods=['GET', 'POST'])
def ai():

    answer = ""

    if request.method == 'POST':

        question = request.form['question']

        answer = f"""

You asked:

{question}

🤖 StudyTube AI is under development.

Soon it will support:

✅ Real AI Chat
✅ Image Generation
✅ Video Generation
✅ Smart Study Assistant
✅ Voice AI

"""

    return render_template(
        'ai.html',
        answer=answer
    )

# =========================
# WATCH PAGE
# =========================

@app.route('/watch/<int:id>')
def watch(id):

    video = Video.query.get(id)

    return render_template(
        'watch.html',
        video=video
    )

# =========================
# CREATE DATABASE
# =========================

with app.app_context():

    db.create_all()

# =========================
# RUN APP
# =========================

if __name__ == '__main__':

    app.run(debug=True)