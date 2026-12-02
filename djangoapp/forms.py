
from django import forms
from .models import Company, Internship, Users


# ---------------- COMPANY FORM ----------------

class CompanyForm(forms.ModelForm):

    class Meta:
        model = Company

        fields = [
            'name',
            'email',
            'phone',
            'location',
            'website'
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'required': True,
                'placeholder': 'Enter company name'
            }),
            'email': forms.EmailInput(attrs={
                'required': True,
                'placeholder': 'Enter company email'
            }),
            'phone': forms.TextInput(attrs={
                'required': True,
                'placeholder': 'Enter phone number'
            }),
            'location': forms.TextInput(attrs={
                'required': True,
                'placeholder': 'Enter company location'
            }),
            'website': forms.URLInput(attrs={
                'placeholder': 'Enter company website (optional)'
            }),
        }

    def clean_name(self):
        value = self.cleaned_data.get('name', '').strip()

        if not value:
            raise forms.ValidationError(
                'Company name is required.'
            )

        return value

    def clean_email(self):
        value = self.cleaned_data.get('email', '').strip()

        if not value:
            raise forms.ValidationError(
                'Company email is required.'
            )

        return value


# ---------------- INTERNSHIP FORM ----------------

class InternshipForm(forms.ModelForm):

    class Meta:
        model = Internship

        fields = [
            'company',
            'title',
            'description',
            'duration',
            'stipend',
            'location',
            'mode'
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'required': True,
                'placeholder': 'Enter internship title'
            }),
            'description': forms.Textarea(attrs={
                'required': True,
                'rows': 4,
                'placeholder': 'Describe the internship'
            }),
            'duration': forms.TextInput(attrs={
                'required': True,
                'placeholder': 'Example: 3 months'
            }),
            'location': forms.TextInput(attrs={
                'required': True,
                'placeholder': 'Enter internship location'
            }),
        }


# ---------------- USERS PROFILE IMAGE FORM ----------------

class StudentProfileForm(forms.ModelForm):

    class Meta:
        model = Users

        fields = ['profile_image']

        widgets = {
            'profile_image': forms.ClearableFileInput(
                attrs={'accept': 'image/*'}
            )
        }
