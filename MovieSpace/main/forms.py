from django import forms
from django.contrib.auth.models import User
from .models import Profile
from movies.models import Review


class UserUpdateForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ["email"]


class ProfileUpdateForm(forms.ModelForm):

    class Meta:
        model = Profile
        fields = ["image", "bio", "phone", "birth_date"]

        widgets = {
            "birth_date": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"}
            ),
            "bio": forms.Textarea(
                attrs={"rows": 4}
            ),
        }
class ReviewUpdateForm(forms.ModelForm):

    class Meta:
        model = Review
        fields = ["text", "score"]

        widgets = {
            "text": forms.Textarea(attrs={"rows": 4})
        }