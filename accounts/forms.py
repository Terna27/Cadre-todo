from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User

DUPLICATE_EMAIL = "An account with that email already exists."


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("email",)
        error_messages = {"email": {"unique": DUPLICATE_EMAIL}}

    def clean_email(self):
        return User.normalize_username(self.cleaned_data["email"]).lower()


class EmailLoginForm(AuthenticationForm):
    username = forms.EmailField(
        label="Email",
        max_length=254,
        widget=forms.EmailInput(attrs={"autocomplete": "username", "autofocus": True}),
    )
    error_messages = {
        "invalid_login": "Email or password is incorrect.",
        "inactive": "Email or password is incorrect.",
    }
