from django import forms
from .models import User, Delivery


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["name", "surname", "email", "password"]


class DeliveryForm(forms.ModelForm):
    class Meta:
        model = Delivery
        fields = ["adress", "date", "weight", "description"]
