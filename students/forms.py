
from django import forms
from .models import StudentProfile


class StudentProfileForm(forms.ModelForm):

    class Meta:
        model = StudentProfile
        fields = [
            'student_number',
            'phone_number',
            'course',
            'year_level',
            'address',
        ]

        widgets = {
            'student_number': forms.TextInput(attrs={
                'placeholder': 'Enter student number'
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': 'Enter phone number'
            }),
            'course': forms.TextInput(attrs={
                'placeholder': 'Enter course'
            }),
            'year_level': forms.Select(),
            'address': forms.Textarea(attrs={
                'placeholder': 'Enter complete address',
                'rows': 3
            }),
        }
