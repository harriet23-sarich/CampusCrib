from django import forms
from .models import Property, PropertyImage, PropertyVideo, PropertyRating


class PropertyForm(forms.ModelForm):

    class Meta:
        model = Property
        fields = [
            'title',
            'description',
            'location',
            'rent',
            'house_type',
            'bedrooms',
            'number_of_beds',
            'amenities',
            'is_available',
        ]

class PropertyImageForm(forms.ModelForm):

    class Meta:
        model = PropertyImage
        fields = ['image']


class PropertyVideoForm(forms.ModelForm):

    class Meta:
        model = PropertyVideo
        fields = ['video']


class PropertyRatingForm(forms.ModelForm):

    class Meta:
        model = PropertyRating
        fields = ['rating']

        widgets = {
            'rating': forms.RadioSelect(
                choices=[
                    (1, '1'),
                    (2, '2'),
                    (3, '3'),
                    (4, '4'),
                    (5, '5'),
                ]
            )
        }