import sqlite3
conn = sqlite3.connect("careermentor.db")
cursor = conn.cursor()
# Delete all resumes
cursor.execute("DELETE FROM resumes")
# Delete all interviews
cursor.execute("DELETE FROM interviews")
conn.commit()
conn.close()
print("Resume and Interview records deleted successfully!")