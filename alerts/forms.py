
from django import forms
from .models import SOSAlert
from contacts.models import EmergencyContact


class SOSAlertForm(forms.ModelForm):

    class Meta:
        model = SOSAlert
        fields = [
            'emergency_contact',
            'description',
            'location',
        ]

        widgets = {
            'emergency_contact': forms.Select(
                attrs={'class': 'form-control'}
            ),
            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Describe your emergency...',
                }
            ),
            'location': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 2,
                    'placeholder': 'Enter your current location...',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        student_profile = kwargs.pop('student_profile')
        super().__init__(*args, **kwargs)

        self.fields['emergency_contact'].queryset = (
            EmergencyContact.objects.filter(student=student_profile)
        )

        self.fields['emergency_contact'].required = False

    def clean_description(self):
        description = self.cleaned_data['description'].strip()

        if not description:
            raise forms.ValidationError(
                'Please provide details about your emergency.'
            )

        return description

    def clean_location(self):
        return self.cleaned_data.get('location', '').strip()
    