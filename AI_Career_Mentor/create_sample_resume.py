from docx import Document
from reportlab.pdfgen import canvas
import os

# Create DOCX
doc = Document()
doc.add_heading('John Doe - Software Engineer Resume', level=1)
doc.add_paragraph('Objective: Highly motivated Software Developer with skills in Python, Java, SQL, Flask, and Communication.')
doc.add_paragraph('Education: Bachelor of Computer Applications (BCA), 2026')
doc.add_paragraph('Skills: Python, Java, HTML, JavaScript, SQL, Flask, Communication, Teamwork, Leadership')
doc.add_paragraph('Projects: Developed AI Career Mentor Web Application using Flask and SQLite.')
doc.add_paragraph('Experience: Software Engineering Intern at Tech Solutions')
doc.add_paragraph('Certifications: Python Certified Developer, SQL Database Specialist')
doc.add_paragraph('Languages: English, Hindi')

docx_path = os.path.join(os.path.dirname(__file__), 'static', 'uploads', 'sample_resume.docx')
doc.save(docx_path)
print("Created sample_resume.docx")

# Create PDF
pdf_path = os.path.join(os.path.dirname(__file__), 'static', 'uploads', 'sample_resume.pdf')
c = canvas.Canvas(pdf_path)
c.drawString(100, 750, "John Doe - Software Engineer Resume")
c.drawString(100, 720, "Objective: Experienced Python and SQL developer looking for Software Developer roles.")
c.drawString(100, 690, "Education: Bachelor of Computer Applications")
c.drawString(100, 660, "Skills: Python, Java, SQL, HTML, Flask, Leadership, Communication, Teamwork")
c.drawString(100, 630, "Projects: AI Career Mentor Application built with Flask")
c.drawString(100, 600, "Experience: 1 year experience as Software Developer")
c.drawString(100, 570, "Certifications: Python Certification")
c.drawString(100, 540, "Languages: English")
c.save()
print("Created sample_resume.pdf")
