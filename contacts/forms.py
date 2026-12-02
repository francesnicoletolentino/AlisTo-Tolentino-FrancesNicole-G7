
from django import forms
from .models import EmergencyContact


class EmergencyContactForm(forms.ModelForm):

    class Meta:
        model = EmergencyContact
        fields = [
            'contact_name',
            'relationship',
            'phone_number',
            'email',
            'is_primary',
        ]

        widgets = {
            'contact_name': forms.TextInput(attrs={
                'placeholder': 'Enter contact name'
            }),
            'relationship': forms.TextInput(attrs={
                'placeholder': 'Example: Parent, Sibling, Guardian'
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': 'Enter phone number'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter email address'
            }),
        }

        labels = {
            'contact_name': 'Contact Name',
            'relationship': 'Relationship',
            'phone_number': 'Phone Number',
            'email': 'Email Address',
            'is_primary': 'Set as Primary Contact',
        }
