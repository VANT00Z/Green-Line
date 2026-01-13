from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class AjaxRegistrationForm(UserCreationForm):
    name = forms.CharField()
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ["name", "surname", "mail", "password"]
