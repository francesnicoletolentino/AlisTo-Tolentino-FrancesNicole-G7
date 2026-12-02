from django.test import TestCase

# Create your tests here.
from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from students.models import StudentProfile
from .models import EmergencyContact


class EmergencyContactTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username='student_one',
            password='TestPass123!',
            role='STUDENT'
        )

        self.other_student = User.objects.create_user(
            username='student_two',
            password='TestPass123!',
            role='STUDENT'
        )

        self.profile = StudentProfile.objects.create(
            user=self.student
        )

        self.other_profile = StudentProfile.objects.create(
            user=self.other_student
        )

        self.contact = EmergencyContact.objects.create(
            student=self.profile,
            contact_name='Parent One',
            relationship='Parent',
            phone_number='09123456789'
        )

        self.other_contact = EmergencyContact.objects.create(
            student=self.other_profile,
            contact_name='Parent Two',
            relationship='Parent',
            phone_number='09987654321'
        )

    def test_login_required_for_contact_list(self):
        response = self.client.get(reverse('contact_list'))

        self.assertEqual(response.status_code, 302)

    def test_student_can_view_own_contacts(self):
        self.client.login(
            username='student_one',
            password='TestPass123!'
        )

        response = self.client.get(reverse('contact_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Parent One')
        self.assertNotContains(response, 'Parent Two')

    def test_student_cannot_edit_another_students_contact(self):
        self.client.login(
            username='student_one',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse(
                'contact_update',
                args=[self.other_contact.id]
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_student_cannot_delete_another_students_contact(self):
        self.client.login(
            username='student_one',
            password='TestPass123!'
        )

        response = self.client.post(
            reverse(
                'contact_delete',
                args=[self.other_contact.id]
            )
        )

        self.assertEqual(response.status_code, 404)

        self.assertTrue(
            EmergencyContact.objects.filter(
                id=self.other_contact.id
            ).exists()
        )