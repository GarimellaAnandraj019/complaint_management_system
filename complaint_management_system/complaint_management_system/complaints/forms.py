from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Complaint

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ["subject", "category", "description"]
        widgets = {
            "subject": forms.TextInput(attrs={"placeholder": "Enter a short subject"}),
            "description": forms.Textarea(attrs={"rows": 6, "placeholder": "Explain your complaint clearly..."}),
        }
