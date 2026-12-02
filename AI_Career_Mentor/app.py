from flask import Flask, render_template, request, redirect, url_for, session, send_file
from docx import Document
import PyPDF2
from reportlab.pdfgen import canvas
from reportlab.lib.colors import navy
from datetime import datetime
from flask_mail import Mail, Message
import sqlite3
import os
import time
from init_db import init_db
app = Flask(__name__)
init_db()
app.secret_key = "careermentor"
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'yourgmail@gmail.com'
app.config['MAIL_PASSWORD'] = 'your_google_app_password'
mail = Mail(app)
@app.route('/')
def home():
    return render_template('landing.html')
@app.route('/welcome')
def welcome():
    return render_template("welcome.html")
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        conn = sqlite3.connect("careermentor.db")
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )
        user = cursor.fetchone()
        print(user)
        conn.close()
        if user:
            session['user'] = user[1]
            session['email'] = user[2]
            return redirect(url_for('dashboard'))
        else:
            return "<h2>Invalid Email or Password</h2>"
    return render_template("login.html")
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        conn = sqlite3.connect("careermentor.db")
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )
        existing = cursor.fetchone()
        if existing:
            conn.close()
            return "<h2>Email already registered</h2>"
        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name, email, password)
        )
        conn.commit()
        print("User Registered Successfully")
        conn.close()
        return redirect('/login')
    return render_template("register.html")
@app.route('/profile')
def profile():
    if 'user' not in session:
        return redirect(url_for('login'))
    conn = sqlite3.connect("careermentor.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (session['email'],)
    )
    user = cursor.fetchone()
    conn.close()
    return render_template("profile.html", user=user)
@app.route('/interview_tips')
def interview_tips():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template("interview_tips.html")
@app.route('/career_roadmap')
def career_roadmap():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template("career_roadmap.html")
@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    conn = sqlite3.connect("careermentor.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT COUNT(*) FROM resumes"
    )
    total_resumes = cursor.fetchone()[0]
    cursor.execute(
        "SELECT COUNT(*) FROM interviews"
    )
    total_interviews = cursor.fetchone()[0]
    cursor.execute(
        "SELECT AVG(MIN(ats_score, 100)) FROM resumes"
    )
    avg_ats = cursor.fetchone()[0]
    if avg_ats is None:
        avg_ats = 0
    cursor.execute(
        "SELECT AVG(MIN(score, 100)) FROM interviews"
    )
    avg_score = cursor.fetchone()[0]
    if avg_score is None:
        avg_score = 0
    cursor.execute(
        "SELECT MAX(MIN(ats_score, 100)) FROM resumes"
    )
    highest_ats = cursor.fetchone()[0]
    if highest_ats is None:
        highest_ats = 0
    cursor.execute(
        "SELECT MAX(MIN(score, 100)) FROM interviews"
    )
    best_score = cursor.fetchone()[0]
    if best_score is None:
        best_score = 0
    conn.close()
    avg_ats = min(round(avg_ats), 100)
    avg_score = min(round(avg_score), 100)
    highest_ats = min(round(highest_ats), 100)
    best_score = min(round(best_score), 100)
    today = datetime.now().strftime("%d-%m-%Y")
    resume_progress = min(avg_ats, 100)
    interview_progress = min(avg_score, 100)
    return render_template(
        "dashboard.html",
        user=session.get("user"),
        total_resumes=total_resumes,
        total_interviews=total_interviews,
        avg_ats=avg_ats,
        avg_score=avg_score,
        highest_ats=highest_ats,
        best_score=best_score,
        today=today,
        resume_progress=resume_progress,
        interview_progress=interview_progress
    )
@app.route('/about')
def about():
    return render_template('about.html')
@app.route('/contact')
def contact():
    return render_template("contact.html")
@app.route('/resume', methods=['GET', 'POST'])
def resume():
    if request.method == 'POST':
        time.sleep(1)
        file = request.files['resume']
        if file:
            filename = file.filename.lower()
            if not (
                filename.endswith(".docx")
                or filename.endswith(".pdf")
            ):
                return "Please upload only DOCX or PDF resume."
            upload_folder = os.path.join(
                app.root_path,
                "static",
                "uploads"
            )
            os.makedirs(upload_folder, exist_ok=True)
            upload_path = os.path.join(
                upload_folder,
                filename
            )
            print(upload_path)
            file.save(upload_path)
            text = ""
            if filename.endswith(".docx"):
                doc = Document(upload_path)
                for para in doc.paragraphs:
                    text += para.text + "\n"
            elif filename.endswith(".pdf"):
                with open(upload_path, "rb") as pdf_file:
                    reader = PyPDF2.PdfReader(pdf_file)
                    for page in reader.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
            else:
                return "<h3>Only DOCX and PDF files are allowed.</h3>"
            print(text)
            all_skills = [
                "Python",
                "Java",
                "HTML",
                "JavaScript",
                "SQL",
                "C",
                "C++",
                "Flask",
                "Teacher",
                "Teaching",
                "English",
                "Hindi",
                "Communication",
                "Leadership",
                "Teamwork"
            ]
            skills = []
            for skill in all_skills:
                if skill.lower() in text.lower():
                    skills.append(skill)
            print(skills)
            job_role = "General"
            if "Python" in skills or "Java" in skills:
                job_role = "Software Developer"
            elif (
                "Teacher" in skills
                or "Teaching" in skills
                or "English" in skills
                or "Hindi" in skills
            ):
                job_role = "Teacher"
            elif "SQL" in skills:
                job_role = "Database Developer"
            elif "HTML" in skills:
                job_role = "Frontend Developer"
            suggestions = []
            if "Python" not in skills:
                suggestions.append(
                    "Learn Python programming."
                )
            if "SQL" not in skills:
                suggestions.append(
                    "Add SQL skills."
                )
            if "Communication" not in skills:
                suggestions.append(
                    "Improve communication skills."
                )
            if "Leadership" not in skills:
                suggestions.append(
                    "Develop leadership skills."
                )
            if "Teamwork" not in skills:
                suggestions.append(
                    "Mention teamwork experience."
                )
            strengths = []
            if "Communication" in skills:
                strengths.append(
                    "Good Communication Skills"
                )
            if "Leadership" in skills:
                strengths.append(
                    "Leadership Quality"
                )
            if "Python" in skills:
                strengths.append(
                    "Programming Knowledge"
                )
            if "Teaching" in skills:
                strengths.append(
                    "Teaching Skills"
                )
            if "English" in skills:
                strengths.append(
                    "Good English Communication"
                )
            total_skills = len(all_skills)
            found_skills = len(skills)
            ats_score = int(
                (found_skills / total_skills) * 100
            )
            sections = {
                "Objective":
                    "✅ Found"
                    if "objective" in text.lower()
                    else "❌ Missing",
                "Education":
                    "✅ Found"
                    if "education" in text.lower()
                    else "❌ Missing",
                "Skills":
                    "✅ Found"
                    if "skills" in text.lower()
                    else "❌ Missing",
                "Projects":
                    "✅ Found"
                    if "project" in text.lower()
                    else "❌ Missing",
                "Experience":
                    "✅ Found"
                    if "experience" in text.lower()
                    else "❌ Missing",
                "Certifications":
                    "✅ Found"
                    if "certification" in text.lower()
                    else "❌ Missing",
                "Languages":
                    "✅ Found"
                    if "language" in text.lower()
                    else "❌ Missing"
            }
            if len(skills) >= 5:
                ats_score += 30
            elif len(skills) >= 3:
                ats_score += 20
            elif len(skills) >= 1:
                ats_score += 10
            if "education" in text.lower():
                ats_score += 20
            if "experience" in text.lower():
                ats_score += 15
            if "project" in text.lower():
                ats_score += 15
            if "certification" in text.lower():
                ats_score += 10
            if (
                "language" in text.lower()
                or "english" in text.lower()
                or "hindi" in text.lower()
            ):
                ats_score += 10
            ats_score = min(ats_score, 100)
            if ats_score >= 80:
                ats_status = "Excellent Resume"
            elif ats_score >= 60:
                ats_status = "Good Resume"
            elif ats_score >= 40:
                ats_status = "Average Resume"
            else:
                ats_status = "Needs Improvement"
            if ats_score >= 80:
                readiness = "Excellent"
            elif ats_score >= 60:
                readiness = "Job Ready"
            elif ats_score >= 40:
                readiness = "Intermediate"
            else:
                readiness = "Beginner"
            questions = []
            if "Python" in skills:
                questions.append(
                    "What is Python?"
                )
                questions.append(
                    "What is a List?"
                )
                questions.append(
                    "What is a Dictionary?"
                )
            if "Java" in skills:
                questions.append(
                    "What is OOP in Java?"
                )
            if "HTML" in skills:
                questions.append(
                    "What is HTML?"
                )
                questions.append(
                    "What is Semantic HTML?"
                )
            if "SQL" in skills:
                questions.append(
                    "What is SQL?"
                )
                questions.append(
                    "What is JOIN?"
                )
            if (
                "Teacher" in skills
                or "Teaching" in skills
                or "English" in skills
                or "Hindi" in skills
            ):
                questions.append(
                    "What are the qualities of a good teacher?"
                )
                questions.append(
                    "How do you manage a classroom?"
                )
            if "Communication" in skills:
                questions.append(
                    "How do you communicate with a team?"
                )
            print(questions)
            if len(questions) == 0:
                questions.append(
                    "Tell me about yourself."
                )
            session['questions'] = questions
            conn = sqlite3.connect(
                "careermentor.db"
            )
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM resumes WHERE filename=?",
                (filename,)
            )
            existing = cursor.fetchone()
            if existing:
                cursor.execute(
                    """
                    UPDATE resumes
                    SET job_role=?, ats_score=?
                    WHERE filename=?
                    """,
                    (
                        job_role,
                        ats_score,
                        filename
                    )
                )
                print(
                    "Resume updated successfully!"
                )
            else:
                cursor.execute(
                    """
                    INSERT INTO resumes
                    (filename, job_role, ats_score)
                    VALUES (?, ?, ?)
                    """,
                    (
                        filename,
                        job_role,
                        ats_score
                    )
                )
                print(
                    "Resume saved successfully!"
                )
            conn.commit()
            conn.close()
            return render_template(
                "resume_result.html",
                filename=filename,
                skills=skills,
                job_role=job_role,
                ats_score=ats_score,
                ats_status=ats_status,
                strengths=strengths,
                readiness=readiness,
                suggestions=suggestions,
                sections=sections,
                questions=questions,
                text=text
            )
    return render_template('resume.html')
@app.route('/interview', methods=['GET', 'POST'])
def interview():
    questions = session.get(
        'questions',
        []
    )
    if request.method == 'POST':
        answer = request.form['answer']
        keywords = [
            "patient",
            "communication",
            "knowledge",
            "motivate",
            "students",
            "responsible",
            "learning",
            "teaching",
            "discipline",
            "classroom",
            "feedback",
            "environment",
            "participation",
            "respect",
            "support",
            "leadership",
            "planning",
            "creative",
            "confidence",
            "teamwork"
        ]
        found_keywords = []
        for word in keywords:
            if word.lower() in answer.lower():
                found_keywords.append(word)
        total_keywords = len(keywords)
        score = int(
            (len(found_keywords) / total_keywords) * 100
        )
        score = min(score, 100)
        if score >= 80:
            feedback = "Excellent"
        elif score >= 60:
            feedback = "Good"
        elif score >= 40:
            feedback = "Average"
        else:
            feedback = "Need Improvement"
        conn = sqlite3.connect(
            "careermentor.db"
        )
        cursor = conn.cursor()
        question = request.form['question']
        cursor.execute(
            """
            INSERT INTO interviews
            (question, answer, score, feedback)
            VALUES (?, ?, ?, ?)
            """,
            (
                question,
                answer,
                score,
                feedback
            )
        )
        conn.commit()
        conn.close()
        print(
            "Interview Result Saved Successfully!"
        )
        return render_template(
            "answer_result.html",
            answer=answer,
            found_keywords=found_keywords,
            score=score,
            feedback=feedback
        )
    return render_template(
        'interview.html',
        questions=questions
    )
@app.route('/resume_history')
def resume_history():
    search = request.args.get(
        "search",
        ""
    )
    conn = sqlite3.connect(
        "careermentor.db"
    )
    cursor = conn.cursor()
    if search:
        cursor.execute(
            """
            SELECT *
            FROM resumes
            WHERE filename LIKE ?
            OR job_role LIKE ?
            """,
            (
                '%' + search + '%',
                '%' + search + '%'
            )
        )
    else:
        cursor.execute(
            "SELECT * FROM resumes"
        )
    resumes = cursor.fetchall()
    conn.close()
    return render_template(
        "resume_history.html",
        resumes=resumes,
        search=search
    )
@app.route('/download_resume/<filename>')
def download_resume(filename):
    file_path = os.path.join(
        app.root_path,
        "static",
        "uploads",
        filename
    )
    if os.path.exists(file_path):
        return send_file(
            file_path,
            as_attachment=True
        )
    return "<h3>Resume file not found!</h3>"
@app.route('/delete_resume/<int:id>')
def delete_resume(id):
    conn = sqlite3.connect(
        "careermentor.db"
    )
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM resumes WHERE id=?",
        (id,)
    )
    conn.commit()
    conn.close()
    return redirect(
        url_for('resume_history')
    )
@app.route('/interview_history')
def interview_history():
    search = request.args.get(
        "search",
        ""
    )
    conn = sqlite3.connect(
        "careermentor.db"
    )
    cursor = conn.cursor()
    if search:
        cursor.execute(
            """
            SELECT *
            FROM interviews
            WHERE question LIKE ?
            OR feedback LIKE ?
            """,
            (
                '%' + search + '%',
                '%' + search + '%'
            )
        )
    else:
        cursor.execute(
            "SELECT * FROM interviews"
        )
    interviews = cursor.fetchall()
    conn.close()
    return render_template(
        "interview_history.html",

        interviews=interviews,

        search=search
    )
@app.route('/delete_interview/<int:id>')
def delete_interview(id):
    conn = sqlite3.connect(
        "careermentor.db"
    )
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM interviews WHERE id=?",
        (id,)
    )
    conn.commit()
    conn.close()
    return redirect(
        url_for('interview_history')
    )
@app.route('/change_password', methods=['GET', 'POST'])
def change_password():
    if 'user' not in session:
        return redirect(
            url_for('login')
        )
    if request.method == 'POST':
        old_password = request.form[
            'old_password'
        ]
        new_password = request.form[
            'new_password'
        ]
        confirm_password = request.form[
            'confirm_password'
        ]
        conn = sqlite3.connect(
            "careermentor.db"
        )
        cursor = conn.cursor()
        cursor.execute(
            "SELECT password FROM users WHERE email=?",
            (session['email'],)
        )
        user = cursor.fetchone()
        if user[0] != old_password:
            conn.close()
            return (
                "<h3>"
                "Old Password is Incorrect!"
                "</h3>"
            )
        if new_password != confirm_password:
            conn.close()
            return (
                "<h3>"
                "New Password and Confirm Password "
                "do not match!"
                "</h3>"
            )
        cursor.execute(
            """
            UPDATE users
            SET password=?
            WHERE email=?
            """,
            (
                new_password,
                session['email']
            )
        )
        conn.commit()
        conn.close()
        return (
            "<h3>Password Updated Successfully!</h3>"
            "<br>"
            "<a href='/profile'>"
            "Back to Profile"
            "</a>"
        )
    return render_template(
        "change_password.html"
    )
@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form['email']
        new_password = request.form[
            'new_password'
        ]
        confirm_password = request.form[
            'confirm_password'
        ]
        if new_password != confirm_password:
            return (
                "<h3>"
                "Passwords do not match!"
                "</h3>"
            )
        conn = sqlite3.connect(
            "careermentor.db"
        )
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )
        user = cursor.fetchone()
        if user:
            cursor.execute(
                """
                UPDATE users
                SET password=?
                WHERE email=?
                """,
                (
                    new_password,
                    email
                )
            )
            conn.commit()
            conn.close()
            return """
            <h2>Password Reset Successfully!</h2>
            <a href="/login">Go to Login</a>
            """
        conn.close()
        return (
            "<h3>Email not found!</h3>"
        )
    return render_template(
        "forgot_password.html"
    )
@app.route('/download_report')
def download_report():
    conn = sqlite3.connect(
        "careermentor.db"
    )
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT filename, job_role, ats_score
        FROM resumes
        ORDER BY id DESC
        LIMIT 1
        """
    )
    resume = cursor.fetchone()
    conn.close()
    file_path = os.path.join(
        os.getcwd(),
        "Resume_Report.pdf"
    )
    pdf = canvas.Canvas(
        file_path
    )
    logo_path = os.path.join(
        app.root_path,
        "static",
        "images",
        "logo.png"
    )
    if os.path.exists(logo_path):
        pdf.drawImage(
            logo_path,
            275,
            760,
            width=50,
            height=50
        )
    pdf.setStrokeColor(navy)
    pdf.setLineWidth(3)
    pdf.rect(
        30,
        30,
        535,
        780
    )
    pdf.setFont(
        "Helvetica-Bold",
        24
    )
    pdf.drawCentredString(
        300,
        725,
        "AI Career Mentor"
    )
    pdf.setFont(
        "Helvetica-Bold",
        18
    )
    pdf.drawCentredString(
        300,
        695,
        "RESUME ANALYSIS REPORT"
    )
    pdf.setFont(
        "Helvetica-Bold",
        14
    )
    pdf.drawString(
        60,
        650,
        "Student Details"
    )
    pdf.setFont(
        "Helvetica",
        13
    )
    pdf.drawString(
        60,
        625,
        f"Name : {session.get('user', 'Student')}"
    )
    pdf.drawString(
        60,
        605,
        f"Email : {session.get('email', '-')}"
    )
    if resume:
        pdf.setFont(
            "Helvetica-Bold",
            14
        )
        pdf.drawString(
            60,
            565,
            "Resume Information"
        )
        pdf.setFont(
            "Helvetica",
            13
        )
        pdf.drawString(
            60,
            540,
            f"Resume File : {resume[0]}"
        )
        pdf.drawString(
            60,
            520,
            f"Job Role : {resume[1]}"
        )
        report_ats = min(
            int(resume[2]),
            100
        )
        pdf.drawString(
            60,
            500,
            f"ATS Score : {report_ats}%"
        )
        if report_ats >= 80:
            status = "Excellent Resume"
            readiness = "Job Ready"
        elif report_ats >= 60:
            status = "Good Resume"
            readiness = "Intermediate"
        else:
            status = "Needs Improvement"
            readiness = "Beginner"
        pdf.drawString(
            60,
            475,
            f"Resume Status : {status}"
        )
        pdf.drawString(
            60,
            455,
            f"Job Readiness : {readiness}"
        )
        pdf.setFont(
            "Helvetica-Bold",
            14
        )
        pdf.drawString(
            60,
            415,
            "Suggestions"
        )
        pdf.setFont(
            "Helvetica",
            13
        )
        pdf.drawString(
            80,
            390,
            "• Learn SQL"
        )
        pdf.drawString(
            80,
            370,
            "• Improve Communication Skills"
        )
        pdf.drawString(
            80,
            350,
            "• Add More Projects"
        )
    today = datetime.now().strftime(
        "%d-%m-%Y"
    )
    pdf.setFont(
        "Helvetica",
        13
    )
    pdf.drawString(
        60,
        300,
        f"Report Date : {today}"
    )
    pdf.setFont(
        "Helvetica-Oblique",
        14
    )
    pdf.drawString(
        60,
        270,
        "Thank you for using AI Career Mentor."
    )
    pdf.line(
        410,
        180,
        540,
        180
    )
    pdf.setFont(
        "Helvetica",
        12
    )
    pdf.drawString(
        425,
        160,
        "AI Career Mentor"
    )
    pdf.drawString(
        445,
        145,
        "Authorized"
    )
    pdf.setFont(
        "Helvetica",
        10
    )
    pdf.drawCentredString(
        300,
        60,
        "© 2026 AI Career Mentor | Developed by BCA Student"
    )
    pdf.save()
    return send_file(
        file_path,
        as_attachment=True
    )
@app.route('/download_certificate')
def download_certificate():
    conn = sqlite3.connect(
        "careermentor.db"
    )
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT score
        FROM interviews
        ORDER BY id DESC
        LIMIT 1
        """
    )
    interview = cursor.fetchone()
    conn.close()
    file_path = os.path.join(
        os.getcwd(),
        "Interview_Certificate.pdf"
    )
    pdf = canvas.Canvas(
        file_path
    )
    logo_path = os.path.join(
        app.root_path,
        "static",
        "images",
        "logo.png"
    )
    if os.path.exists(logo_path):
        pdf.drawImage(
            logo_path,
            275,
            745,
            width=50,
            height=50
        )
    pdf.setStrokeColor(navy)
    pdf.setLineWidth(4)
    pdf.rect(
        30,
        30,
        535,
        780
    )
    pdf.setFont(
        "Helvetica-Bold",
        26
    )
    pdf.drawCentredString(
        300,
        710,
        "AI Career Mentor"
    )
    pdf.setFont(
        "Helvetica-Bold",
        20
    )
    pdf.drawCentredString(
        300,
        675,
        "CERTIFICATE OF COMPLETION"
    )
    pdf.setFont(
        "Helvetica",
        15
    )
    pdf.drawCentredString(
        300,
        640,
        "This Certificate is Proudly Presented To"
    )
    pdf.setFont(
        "Helvetica-Bold",
        24
    )
    pdf.drawCentredString(
        300,
        595,
        session.get(
            "user",
            "Student"
        )
    )
    pdf.setFont(
        "Helvetica",
        15
    )
    pdf.drawCentredString(
        300,
        555,
        "For Successfully Completing"
    )
    pdf.setFont(
        "Helvetica-Bold",
        18
    )
    pdf.drawCentredString(
        300,
        520,
        "AI Mock Interview Assessment"
    )
    if interview:
        score = min(
            int(interview[0]),
            100
        )
        if score >= 80:
            performance = "Excellent (5/5)"
        elif score >= 60:
            performance = "Good (4/5)"
        elif score >= 40:
            performance = "Average (3/5)"
        else:
            performance = "Needs Improvement (2/5)"
        pdf.setFont(
            "Helvetica-Bold",
            15
        )
        pdf.drawCentredString(
            300,
            470,
            f"Interview Score : {score}%"
        )
        pdf.drawCentredString(
            300,
            440,
            f"Performance : {performance}"
        )
    today = datetime.now().strftime(
        "%d-%m-%Y"
    )
    pdf.setFont(
        "Helvetica",
        13
    )
    pdf.drawCentredString(
        300,
        395,
        f"Date : {today}"
    )
    pdf.setFont(
        "Helvetica-Oblique",
        16
    )
    pdf.drawCentredString(
        300,
        320,
        "Congratulations on Your Achievement!"
    )
    pdf.line(
        410,
        180,
        540,
        180
    )
    pdf.drawString(
        425,
        160,
        "AI Career Mentor"
    )
    pdf.drawString(
        445,
        145,
        "Authorized"
    )
    pdf.setFont(
        "Helvetica",
        10
    )
    pdf.drawCentredString(
        300,
        60,
        "© 2026 AI Career Mentor | Developed by BCA Student"
    )
    pdf.save()
    return send_file(
        file_path,
        as_attachment=True
    )
@app.route("/email_report")
def email_report():
    file_path = os.path.join(
        os.getcwd(),
        "Resume_Report.pdf"
    )
    msg = Message(
        "AI Career Mentor Report",
        sender=app.config[
            'MAIL_USERNAME'
        ],
        recipients=[
            session['email']
        ]
    )
    msg.body = """
AI Career Mentor Report
Please find your Resume Report attached.
Thank you for using AI Career Mentor.
"""
    with open(
        file_path,
        "rb"
    ) as fp:
        msg.attach(
            "Resume_Report.pdf",
            "application/pdf",
            fp.read()
        )
    mail.send(msg)
    return (
        "<h2>"
        "Email Sent Successfully!"
        "</h2>"
    )
@app.route('/logout')
def logout():
    session.clear()
    return redirect(
        url_for('login')
    )
@app.route('/edit_profile', methods=['GET', 'POST'])
def edit_profile():
    if 'user' not in session:
        return redirect(
            url_for('login')
        )
    conn = sqlite3.connect(
        "careermentor.db"
    )
    cursor = conn.cursor()
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        cursor.execute(
            """
            UPDATE users
            SET name=?, email=?
            WHERE email=?
            """,
            (
                name,
                email,
                session['email']
            )
        )
        conn.commit()
        session['user'] = name
        session['email'] = email
        conn.close()
        return redirect(
            url_for('profile')
        )
    cursor.execute(
        """
        SELECT name, email
        FROM users
        WHERE email=?
        """,
        (session['email'],)
    )
    user = cursor.fetchone()
    conn.close()
    return render_template(
        "edit_profile.html",
        user=user
    )
@app.route('/delete_account')
def delete_account():
    if 'user' not in session:
        return redirect(
            url_for('login')
        )
    conn = sqlite3.connect(
        "careermentor.db"
    )
    cursor = conn.cursor()
    cursor.execute(
        """
        DELETE FROM users
        WHERE email=?
        """,
        (session['email'],)
    )
    cursor.execute(
        "DELETE FROM resumes"
    )
    cursor.execute(
        "DELETE FROM interviews"
    )
    conn.commit()
    conn.close()
    session.clear()
    return redirect(
        url_for('register')
    )
@app.errorhandler(404)
def page_not_found(error):
    return render_template(
        "404.html"
    ), 404
@app.errorhandler(500)
def internal_server_error(error):
    return render_template(
        "500.html"
    ), 500
if __name__ == '__main__':
    app.run(
        debug=True
    )