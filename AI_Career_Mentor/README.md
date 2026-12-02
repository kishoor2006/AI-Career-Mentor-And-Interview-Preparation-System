# AI Career Mentor - Web Application

An end-to-end Python Flask Web Application for ATS Resume Scoring, AI Mock Interviews, Skill Gap Analysis, and Downloadable PDF Reports/Certificates.

## 🚀 How to Run the Application

### Option 1: Double-Click Launcher (Windows)
Double-click `run.bat` to automatically install dependencies and start the local development server at `http://127.0.0.1:5000`.

### Option 2: Manual Command Line
1. Open Terminal or Command Prompt in the project folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Initialize the database:
   ```bash
   python init_db.py
   ```
4. Start the server:
   ```bash
   python app.py
   ```
5. Open browser at `http://127.0.0.1:5000`.

---

## 📁 Project Structure

```
ai_career_mentor/
├── app.py                  # Main Flask App Backend Routes & Controllers
├── init_db.py              # SQLite Database Initializer
├── careermentor.db         # SQLite Database File
├── requirements.txt        # Python Packages List
├── run.bat                 # One-click Windows Launcher
├── static/
│   ├── css/
│   │   └── style.css       # Glassmorphism Theme Styling & Layout
│   ├── images/
│   │   └── logo.png        # Brand Logo Asset
│   └── uploads/            # Directory for uploaded resumes & PDFs
└── templates/              # HTML Templates (Base, Dashboard, Resume, Interview, etc.)
```

---

## 🌟 Key Features
- **ATS Resume Evaluator**: Accepts `.docx` & `.pdf` uploads, detects skills, section audits, and calculates ATS score.
- **AI Mock Interview Practice**: Keyword evaluation algorithm providing performance feedback and scoring.
- **Downloadable PDF Reports & Certificates**: Generates ATS Resume Analysis PDF and Completion Certificates using `reportlab`.
- **User Authentication**: Login, Register, Profile info edit, Password reset.
