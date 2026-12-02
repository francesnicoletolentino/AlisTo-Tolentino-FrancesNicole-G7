
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

from .models import StudentProfile

User = get_user_model()


class StudentManagementTests(TestCase):

    def setUp(self):
        self.admin = User.objects.create_user(
            username='admin_test',
            password='TestPass123!',
            role='ADMIN'
        )

        self.student_user = User.objects.create_user(
            username='student_test',
            password='TestPass123!',
            role='STUDENT'
        )

        self.other_student_user = User.objects.create_user(
            username='other_student',
            password='TestPass123!',
            role='STUDENT'
        )

        self.student = StudentProfile.objects.create(
            user=self.student_user,
            student_number='2026001',
            course='BS Information Technology',
            year_level='2nd Year'
        )

        self.other_student = StudentProfile.objects.create(
            user=self.other_student_user,
            student_number='2026002',
            course='BS Information Technology',
            year_level='1st Year'
        )

    def test_student_list_requires_login(self):
        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 302)

    def test_student_cannot_access_admin_student_list(self):
        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 403)

    def test_admin_can_access_student_list(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.get(reverse('student_list'))
        self.assertEqual(response.status_code, 200)

    def test_admin_can_view_student_record(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse('student_detail', args=[self.student.id])
        )

        self.assertEqual(response.status_code, 200)

    def test_student_cannot_view_student_record(self):
        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse('student_detail', args=[self.student.id])
        )

        self.assertEqual(response.status_code, 403)

    def test_admin_can_update_student_record(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.post(
            reverse('student_update', args=[self.student.id]),
            {
                'student_number': '2026999',
                'phone_number': '09123456789',
                'course': 'BS Information Technology',
                'year_level': '2nd Year',
                'address': 'Cebu City'
            }
        )

        self.student.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.student.student_number, '2026999')

    def test_invalid_year_level_is_rejected(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.post(
            reverse('student_update', args=[self.student.id]),
            {
                'student_number': '2026001',
                'phone_number': '09123456789',
                'course': 'BS Information Technology',
                'year_level': 'Invalid Year',
                'address': 'Cebu City'
            }
        )

        self.student.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.student.year_level, '2nd Year')

    def test_admin_cannot_update_nonexistent_student(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse('student_update', args=[99999])
        )

        self.assertEqual(response.status_code, 404)

    def test_student_delete_requires_post(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse('student_delete', args=[self.student.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            StudentProfile.objects.filter(id=self.student.id).exists()
        )

    def test_admin_can_delete_student_profile(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.post(
            reverse('student_delete', args=[self.student.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            StudentProfile.objects.filter(id=self.student.id).exists()
        )
        self.assertTrue(
            User.objects.filter(id=self.student_user.id).exists()
        )
