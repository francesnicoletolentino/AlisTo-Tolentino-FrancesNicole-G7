from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.urls import reverse

from .models import User


class AccountTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username='student_test',
            email='student@example.com',
            password='TestPass123!',
            role='STUDENT'
        )

        self.admin = User.objects.create_user(
            username='admin_test',
            email='admin@example.com',
            password='TestPass123!',
            role='ADMIN'
        )

    def test_registration_creates_account(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newstudent',
                'email': 'newstudent@example.com',
                'password1': 'StrongPass123!Secure',
                'password2': 'StrongPass123!Secure',
            }
        )

        self.assertRedirects(response, reverse('login'))

        self.assertTrue(
            User.objects.filter(
                username='newstudent'
            ).exists()
        )

    def test_login_required_for_profile(self):
        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 302)

    def test_student_can_access_own_profile(self):
        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 200)

    def test_student_cannot_access_admin_dashboard(self):
        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse('admin_dashboard')
        )

        self.assertEqual(response.status_code, 403)

    def test_admin_can_access_admin_dashboard(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse('admin_dashboard')
        )

        self.assertEqual(response.status_code, 200)