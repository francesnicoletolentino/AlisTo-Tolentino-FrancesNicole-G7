
from django.test import TestCase
from django.urls import reverse

from accounts.models import User
from students.models import StudentProfile
from contacts.models import EmergencyContact
from .models import SOSAlert
from .forms import SOSAlertForm


class SOSAlertFormTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username='student_test',
            password='TestPass123!',
            role='STUDENT'
        )

        self.profile = StudentProfile.objects.create(
            user=self.student
        )

        self.contact = EmergencyContact.objects.create(
            student=self.profile,
            contact_name='Test Contact',
            relationship='Parent',
            phone_number='09123456789'
        )

    def test_empty_description_is_invalid(self):
        form = SOSAlertForm(
            data={
                'emergency_contact': '',
                'description': '',
                'location': 'Cebu City'
            },
            student_profile=self.profile
        )

        self.assertFalse(form.is_valid())

    def test_student_can_only_select_own_contacts(self):
        other_student = User.objects.create_user(
            username='other_student',
            password='TestPass123!',
            role='STUDENT'
        )

        other_profile = StudentProfile.objects.create(
            user=other_student
        )

        other_contact = EmergencyContact.objects.create(
            student=other_profile,
            contact_name='Other Contact',
            relationship='Parent',
            phone_number='09987654321'
        )

        form = SOSAlertForm(
            student_profile=self.profile
        )

        contact_ids = list(
            form.fields['emergency_contact']
            .queryset.values_list('id', flat=True)
        )

        self.assertIn(self.contact.id, contact_ids)
        self.assertNotIn(other_contact.id, contact_ids)


class SOSAlertViewTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username='student_test',
            password='TestPass123!',
            role='STUDENT'
        )

        self.other_student = User.objects.create_user(
            username='other_student',
            password='TestPass123!',
            role='STUDENT'
        )

        self.admin = User.objects.create_user(
            username='admin_test',
            password='TestPass123!',
            role='ADMIN'
        )

        self.alert = SOSAlert.objects.create(
            created_by=self.student,
            description='Test emergency',
            location='Cebu City'
        )

    def test_student_can_create_alert(self):
        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        response = self.client.post(
            reverse('create_alert'),
            {
                'emergency_contact': '',
                'description': 'Need emergency assistance',
                'location': 'Lapu-Lapu City'
            }
        )

        self.assertRedirects(
            response,
            reverse('my_alerts')
        )

        self.assertTrue(
            SOSAlert.objects.filter(
                created_by=self.student,
                description='Need emergency assistance'
            ).exists()
        )

    def test_student_can_only_view_own_alerts(self):
        SOSAlert.objects.create(
            created_by=self.other_student,
            description='Another student emergency',
            location='Cebu City'
        )

        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse('my_alerts')
        )

        self.assertContains(response, 'Test emergency')
        self.assertNotContains(
            response,
            'Another student emergency'
        )

    def test_student_cannot_access_admin_alerts(self):
        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse('admin_alerts')
        )

        self.assertEqual(response.status_code, 403)

    def test_admin_can_access_admin_alerts(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.get(
            reverse('admin_alerts')
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test emergency')

    def test_admin_can_update_alert_status(self):
        self.client.login(
            username='admin_test',
            password='TestPass123!'
        )

        response = self.client.post(
            reverse(
                'update_alert_status',
                args=[self.alert.id]
            ),
            {
                'status': SOSAlert.Status.ACKNOWLEDGED
            }
        )

        self.assertRedirects(
            response,
            reverse('admin_alerts')
        )

        self.alert.refresh_from_db()

        self.assertEqual(
            self.alert.status,
            SOSAlert.Status.ACKNOWLEDGED
        )

    def test_student_cannot_update_alert_status(self):
        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        response = self.client.post(
            reverse(
                'update_alert_status',
                args=[self.alert.id]
            ),
            {
                'status': SOSAlert.Status.RESOLVED
            }
        )

        self.assertEqual(response.status_code, 403)

        self.alert.refresh_from_db()

        self.assertEqual(
            self.alert.status,
            SOSAlert.Status.PENDING
        )

    def test_student_can_cancel_own_pending_alert(self):
        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        response = self.client.post(
            reverse(
                'cancel_alert',
                args=[self.alert.id]
            )
        )

        self.assertRedirects(
            response,
            reverse('my_alerts')
        )

        self.alert.refresh_from_db()

        self.assertEqual(
            self.alert.status,
            SOSAlert.Status.CANCELLED
        )

    def test_student_cannot_cancel_another_students_alert(self):
        self.client.login(
            username='other_student',
            password='TestPass123!'
        )

        response = self.client.post(
            reverse(
                'cancel_alert',
                args=[self.alert.id]
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_student_cannot_cancel_acknowledged_alert(self):
        self.alert.status = SOSAlert.Status.ACKNOWLEDGED
        self.alert.save()

        self.client.login(
            username='student_test',
            password='TestPass123!'
        )

        self.client.post(
            reverse(
                'cancel_alert',
                args=[self.alert.id]
            )
        )

        self.alert.refresh_from_db()

        self.assertEqual(
            self.alert.status,
            SOSAlert.Status.ACKNOWLEDGED
        )