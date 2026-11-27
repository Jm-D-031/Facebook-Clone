from django import forms
from .models import Profile


class ProfileImagesForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['profile_picture', 'cover_photo']
        widgets = {
            'profile_picture': forms.FileInput(attrs={
                'accept': 'image/*',
                'id': 'id_profile_picture',
                'onchange': 'this.form.submit()',
            }),
            'cover_photo': forms.FileInput(attrs={
                'accept': 'image/*',
                'id': 'id_cover_photo',
                'onchange': 'this.form.submit()',
            }),
        }
