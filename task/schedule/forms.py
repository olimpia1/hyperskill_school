from django import forms
from schedule.models import Course


class SearchForm(forms.Form):
    q = forms.CharField(max_length=255)


class ApplicationForm(forms.Form):
    name = forms.CharField(label="Name", max_length=255)
    surname = forms.CharField(label="Surname", max_length=255)
    age = forms.IntegerField()
    course = forms.ModelMultipleChoiceField(
        queryset=Course.objects.all(),
        widget=forms.SelectMultiple
    )


class LoginForm(forms.Form):
    username = forms.CharField(label="Username", max_length=255)
    password = forms.CharField(label="Password", max_length=255, widget=forms.PasswordInput)
