import unittest
import os
import sqlite3
import app as app_module
from init_db import init_db

TEST_DB_NAME = os.path.join(app_module.app.root_path, "test_careermentor.db")

class TestAICareerMentor(unittest.TestCase):
    def setUp(self):
        app_module.app.config['TESTING'] = True
        app_module.app.config['WTF_CSRF_ENABLED'] = False
        app_module.DB_NAME = TEST_DB_NAME
        init_db(TEST_DB_NAME)
        self.client = app_module.app.test_client()

    def tearDown(self):
        if os.path.exists(TEST_DB_NAME):
            try:
                os.remove(TEST_DB_NAME)
            except Exception:
                pass

    def test_routes(self):
        # Test Home
        res = self.client.get('/')
        self.assertEqual(res.status_code, 200)

        # Test Welcome
        res = self.client.get('/welcome')
        self.assertEqual(res.status_code, 200)

        # Test Login GET
        res = self.client.get('/login')
        self.assertEqual(res.status_code, 200)

        # Test Register POST
        res = self.client.post('/register', data={
            'name': 'Test Student',
            'email': 'test@example.com',
            'password': 'password123'
        }, follow_redirects=True)
        self.assertEqual(res.status_code, 200)

        # Test Login POST
        res = self.client.post('/login', data={
            'email': 'test@example.com',
            'password': 'password123'
        }, follow_redirects=True)
        self.assertEqual(res.status_code, 200)

        # Test Dashboard GET
        res = self.client.get('/dashboard')
        self.assertEqual(res.status_code, 200)

        # Test Resume Upload POST with sample_resume.docx
        sample_path = os.path.join(app_module.app.root_path, 'static', 'uploads', 'sample_resume.docx')
        with open(sample_path, 'rb') as f:
            res = self.client.post('/resume', data={
                'resume': (f, 'sample_resume.docx')
            }, content_type='multipart/form-data')
            self.assertEqual(res.status_code, 200)

        # Test Interview POST
        res = self.client.post('/interview', data={
            'question': 'What is Python?',
            'answer': 'Python is a high-level programming language known for readability, teamwork, and communication.'
        })
        self.assertEqual(res.status_code, 200)

        # Test PDF Report Generation
        res = self.client.get('/download_report')
        self.assertEqual(res.status_code, 200)

        # Test PDF Certificate Generation
        res = self.client.get('/download_certificate')
        self.assertEqual(res.status_code, 200)

        # Test Profile GET
        res = self.client.get('/profile')
        self.assertEqual(res.status_code, 200)

        # Test Edit Profile GET
        res = self.client.get('/edit_profile')
        self.assertEqual(res.status_code, 200)

        # Test Change Password GET
        res = self.client.get('/change_password')
        self.assertEqual(res.status_code, 200)

        # Test History pages
        res = self.client.get('/resume_history')
        self.assertEqual(res.status_code, 200)
        res = self.client.get('/interview_history')
        self.assertEqual(res.status_code, 200)

        print("All isolated test suite checks passed!")

if __name__ == '__main__':
    unittest.main()
