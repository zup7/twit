from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import Tweet


class UserRegisterForm(UserCreationForm):
    def clean_username(self):
        username = self.cleaned_data['username']
        forbidden_words = ['shit', 'fuck', 'bobo']

        # Normalize username for case-insensitive checking
        lower_username = username.lower()

        for word in forbidden_words:
            if word in lower_username:
                raise ValidationError(f"Username cannot contain the word '{word}'. Please choose a different name.")

        return username


class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['content', 'image']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 4, 'placeholder': 'What\'s happening?'}),
        }