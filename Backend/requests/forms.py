from django import forms
from .models import PropertyRequest


class PropertyRequestForm(forms.ModelForm):

    class Meta:
        model = PropertyRequest
        fields = [
            'request_type',
            'message',
        ]

        widgets = {
            'request_type': forms.Select(
                attrs={
                    'class': 'form-control'
                }
            ),

            'message': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 5,
                    'placeholder': 'Write a message to the landlord (optional)...'
                }
            ),
        }