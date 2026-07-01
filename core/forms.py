from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'service_needed', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': ' '}),
            'email': forms.EmailInput(attrs={'placeholder': 'me@example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+263 .......'}),
            'service_needed': forms.Select(attrs={'placeholder': 'Select a service'}),
            'message': forms.Textarea(attrs={'placeholder': 'Enter your message here...'}), 

        }   